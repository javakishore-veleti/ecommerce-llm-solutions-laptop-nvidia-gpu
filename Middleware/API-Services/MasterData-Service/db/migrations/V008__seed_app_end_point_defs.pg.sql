-- V008: Seed app_end_point_def with initial data (PostgreSQL)

INSERT INTO app_end_point_def (name, description, end_point_type, source_location, destination_location, category, sub_category, primary_tag)
VALUES
  ('Downloads Base Folder', 'Root folder for all dataset downloads on the local file system.', 'local_file_system', NULL, '/data/downloads', 'Downloads', NULL, 'storage'),
  ('Nike Products 66K Dataset Folder', 'Local folder holding the Nike Products 66K CSV dataset downloaded from HuggingFace.', 'local_file_system', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', '/data/downloads/nike_products_66k', 'Nike Products', 'Nike Products 66K', 'dataset'),
  ('Nike Products 66K CSV File', 'The CSV file containing 66K Nike product records.', 'local_file_system', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', '/data/downloads/nike_products_66k/nike_products.csv', 'Nike Products', 'Nike Products 66K', 'csv'),
  ('HuggingFace Nike Products 66K', 'HuggingFace partner API endpoint for the Nike Products 66K dataset.', 'partner_api', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', NULL, 'Nike Products', 'Nike Products 66K', 'huggingface')
ON CONFLICT DO NOTHING;
