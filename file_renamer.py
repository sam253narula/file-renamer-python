import os

# Set the path to your folder containing the files
folder = '/Users/samarthnarula/Downloads/vyomphotomemoriesPythonrename'

# List all jpg and mp4 files, sort for consistency
files = [f for f in os.listdir(folder) if f.lower().endswith(('.jpg', '.mp4', '.png', '.mp4', '.mov'))]
files.sort()

for idx, filename in enumerate(files, start=1):
    # Get the file extension
    ext = os.path.splitext(filename)[1]
    # Prepare the new filename
    new_name = f"{idx}{ext}"
    # Full paths for rename
    src = os.path.join(folder, filename)
    dst = os.path.join(folder, new_name)
    os.rename(src, dst)

# import os
#
# folder = 'path/to/your/folder'
#
# # Define each extension group (case-insensitive)
# ext_groups = ['.png', '.mp4', '.mov']
#
# for ext in ext_groups:
#     files = [f for f in os.listdir(folder)
#              if f.lower().endswith(ext.lower())]
#     files.sort()
#     for idx, filename in enumerate(files, start=1):
#         # always use the original extension (preserve case: .png, .Png, etc.)
#         original_ext = os.path.splitext(filename)[1]
#         new_name = f"{idx}{original_ext}"
#         src = os.path.join(folder, filename)
#         dst = os.path.join(folder, new_name)
#         os.rename
