// Power Query (M) - Store Sales cleaning steps. Prepared by Elham Ahmed Mohamed.
// Same logic as notebooks/01_data_preprocessing.ipynb. Paste in: Home > Transform data > Advanced Editor.
// Update the file path in Source before running.
let
    Source   = Csv.Document(File.Contents("C:\path\to\Superstore Sales Dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),

    // 1) Types (dates are dd/mm/yyyy text -> use the en-GB culture)
    Typed = Table.TransformColumnTypes(Promoted, {
        {"Row ID", Int64.Type}, {"Order Date", type date}, {"Ship Date", type date}, {"Sales", type number}
    }, "en-GB"),

    // 2) Postal Code must be TEXT (keeps leading zeros): read as text, pad to 5 digits
    PostalText = Table.TransformColumns(Typed, {{"Postal Code", each if _ = null or _ = "" then null else Text.PadStart(Text.BeforeDelimiter(Text.From(_) & ".", "."), 5, "0"), type text}}),

    // 3) Missing Postal Code: Burlington, Vermont -> 05401
    FixZip  = Table.AddColumn(PostalText, "Postal Code Fixed", each if [Postal Code] = null and [City] = "Burlington" and [State] = "Vermont" then "05401" else [Postal Code], type text),
    DropOldZip = Table.RenameColumns(Table.RemoveColumns(FixZip, {"Postal Code"}), {{"Postal Code Fixed", "Postal Code"}}),

    // 4) Clean text: non-breaking space -> normal space, trim
    CleanName = Table.TransformColumns(DropOldZip, {{"Product Name", each Text.Trim(Text.Replace(_, Character.FromNumber(160), " ")), type text}}),

    // 5) Sales to 2 decimals
    Rounded = Table.TransformColumns(CleanName, {{"Sales", each Number.Round(_, 2), type number}}),

    // 6) Remove duplicates (every column except Row ID)
    NoDup = Table.Distinct(Rounded, List.Difference(Table.ColumnNames(Rounded), {"Row ID"}))
in
    NoDup
