# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import json,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
from qgis_style_palette_generator import core
ROOT=Path(__file__).resolve().parents[1]

class CoreTests(unittest.TestCase):
    def test_category_count_and_xml_escaping(self):
        root=__import__('xml.etree.ElementTree',fromlist=['fromstring']).fromstring(core.qml(['A&B','C'],'group'))
        self.assertEqual(len(root.findall('.//category')),2);self.assertEqual(root.find('.//category').attrib['value'],'A&B')
    def test_duplicate_values_and_invalid_colors(self):
        with self.assertRaises(ValueError):core.qml(['A','A'],'field')
        with self.assertRaises(ValueError):core.qml(['A'],'field',start='red')

class CLITests(unittest.TestCase):
    def test_help(self):
        result=subprocess.run([sys.executable,"-m",'qgis_style_palette_generator',"--help"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn("--output",result.stdout)

    def test_documented_example(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory=Path(temporary)
            for item in (ROOT/"examples").iterdir():
                if item.is_file():shutil.copy2(item,directory/item.name)
                else:shutil.copytree(item,directory/item.name)
            arguments=['categories.json', '--field', 'group', '--output', 'palette.qml']
            result=subprocess.run([sys.executable,"-m",'qgis_style_palette_generator',*arguments],cwd=directory,capture_output=True,text=True,env={**__import__("os").environ,"PYTHONPATH":str(ROOT)})
            self.assertEqual(result.returncode,0,result.stderr)
            output=directory/arguments[arguments.index("--output")+1]
            self.assertTrue(output.exists())
