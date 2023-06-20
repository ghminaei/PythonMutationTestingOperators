def revert_source_file(source_file):
    import os

    target = source_file + '.bak'

    os.remove(source_file)
    os.rename(target, source_file)


def copy_source_file(source_file):
    import shutil

    original = source_file
    target = source_file + '.bak'

    shutil.copyfile(original, target)
