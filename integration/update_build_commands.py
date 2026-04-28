#!/usr/bin/env python3

import json

css_files = [
    'index',
    'team',
    'blog',
    'social',
    'contact',
    'privacy_policy',
    '404',
    '500',
]
js_files = [
    'main',
    'index',
    'team',
    'blog',
    'social',
    'contact',
]
package_file = 'integration/package.json'

# ---
# Edit bellow this line only if needed

try:
    with open(package_file, 'r') as f:
        package = json.load(f)
except:
    print('There was an error reading or parsing package.json file')
    exit()

# Edit the variables as needed and add files as you go

# CSS
css_entry = 'src/css'
css_dest = 'build/css'
css_default_opt = '--style compressed --no-source-map'
css_local_opt = '--style expanded --embed-sources'
css_files = ' '.join([f'{css_entry}/{x}.scss:{css_dest}/{x}.css' for x in css_files])

package['scripts']['build_css'] = f'sass {css_default_opt} {css_files}'
package['scripts']['build_css:local'] = f'sass {css_local_opt} {css_files}'
package['scripts']['build_css:watch'] = f'sass --watch {css_local_opt} {css_files}'

# JS
js_entry = 'src/js'
js_dest = 'build/js'
js_default_opt = '--bundle --minify'
js_local_opt = '--bundle --sourcemap=inline'
js_files = ' '.join([f'{js_entry}/{x}.js' for x in js_files])

package['scripts']['build_js'] = f'esbuild {js_default_opt} --outdir={js_dest} {js_files}'
package['scripts']['build_js:local'] = f'esbuild {js_local_opt} --outdir={js_dest} {js_files}'
package['scripts']['build_js:watch'] = f'esbuild --watch {js_local_opt} --outdir={js_dest} {js_files}'

with open(package_file, 'w') as f:
    json.dump(package, f, indent=4)

