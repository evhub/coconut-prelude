#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97a66767

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_doctemplates.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.DocTemplates, with doctemplates' own examples.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import json  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.Data.Aeson import decode  #11 (line in Coconut source)
from prelude.Data.Aeson import encode  #11 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #11 (line in Coconut source)
from prelude.Text.DocLayout import hsep  #12 (line in Coconut source)
from prelude.Text.DocLayout import render  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.DocTemplates")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Text.DocTemplates import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Empty  #14 (line in Coconut source)
from prelude.Text.Read import readMaybe  #15 (line in Coconut source)


# (the values, a template, and what it makes)
_examples = {  #19 (line in Coconut source)
    "nest": ({'foo': 1, 'baz': ['a', 'b'], 'bim': {'zub': 'sim'}, 'sup': 'a multiline\nstring'}, r"""    $sup$
   $sup$

   $^$$sup$

$bim.zub$ $^$$sup$

$bim.zub$ $^$$foo$
          bar $sup$

$for(baz)$
1. $^$Hello
   $if(it)$
     $it$
   $endif$
$endfor$

  $^$hey $sup$
  hey $sup$

  hey $sup$

  hey
  $if(foo)$

  $foo$
  $endif$
  hey
""", r"""    a multiline
    string
   a multiline
   string

   a multiline
   string

sim a multiline
    string

sim 1
    bar a multiline
    string

1. Hello
     a
1. Hello
     b

  hey a multiline
  string
  hey a multiline
  string

  hey a multiline
  string

  hey

  1
  hey
"""),  #80 (line in Coconut source)
    "pipes": ({'foo': 1,  #81 (line in Coconut source)
    'bar': None,  #82 (line in Coconut source)
    'baz': ['a', 'b'],  #83 (line in Coconut source)
    'bim': {'Zub': 'Sim'},  #84 (line in Coconut source)
    'sup': [{'biz': 'qux'}, {'sax': 2}],  #85 (line in Coconut source)
    'items': ['one with\na line break', 'two', 'three with\na line break'],  #86 (line in Coconut source)
    'hasblanks': 'hello\n\n',  #87 (line in Coconut source)
    'hasblanksmap': {'a': 'hello\n\n', 'b': 'there\n\n'},  #88 (line in Coconut source)
    'digits': [1, 5, 20]}, r"""$bar/length$
$baz/length$
$bim.Zub/length$
$bim/length$
$sup/length$

$baz/uppercase[, ]$

$for(baz)$
$it$
$it/uppercase$
$baz$
$baz/uppercase$
$endfor$

$for(bim/pairs)$
$it.key$: $it.value$
$bim.key$: $bim.value/lowercase$
$endfor$

$for(baz/pairs)$
$it.key/roman/uppercase/right 4$. $it.value$
$endfor$

$items/pairs/reverse:enum()$

($hasblanks/chomp$)

$for(hasblanksmap/chomp/pairs/uppercase)$
$it.key$ ($it.value$)
$endfor$

$digits/roman[ ]$

$for(bim/uppercase)$
$it.Zub$
$endfor$

$digits/first$
$digits/last$
$for(digits/rest)$
$it$
$endfor$
$for(digits/allbutlast)$
$it$
$endfor$
$foo/first$
""", r"""0
2
3
1
2

A, B

a
A
a
A
b
B
b
B

Zub: Sim
Zub: sim

   I. a
  II. b

C.  three with
    a line break
B.  two
A.  one with
    a line break


(hello)

A (HELLO)
B (THERE)

i v xx

SIM

1
20
5
20
1
5
1
"""),  #182 (line in Coconut source)
    "partials": ({'employee': [{'name': {'first': 'John', 'last': 'Doe'}},  #183 (line in Coconut source)
              {'name': {'first': 'Omar', 'last': 'Smith'}, 'salary': '30000'},  #184 (line in Coconut source)
              {'name': {'first': 'Sara', 'last': 'Chen'}, 'salary': '60000'}]}, r"""$for(employee)$
$it:name()$
$endfor$

$employee:name()[, ]$

$employee:name()$

$employee:name.tex()[; ]$

---
  $boilerplate()$
---
$partial_foo()$
""", r"""(John) Doe
(Omar) Smith
(Sara) Chen

(John) Doe, (Omar) Smith, (Sara) Chen

(John) Doe(Omar) Smith(Sara) Chen

\name{John}{Doe}; \name{Omar}{Smith}; \name{Sara}{Chen}

---
  BOILERPLATE
  HERE
---
Hello
"""),  #214 (line in Coconut source)
    "pad": ({'sup': 'a multiline\nstring',  #215 (line in Coconut source)
    'baz': ['a\nb', 'b\nc\nd'],  #216 (line in Coconut source)
    'employee': [{'name': {'first': 'John', 'last': 'Doe'}},  #217 (line in Coconut source)
                 {'name': {'first': 'Omar', 'last': 'Smith'}, 'salary': '30000'},  #218 (line in Coconut source)
                 {'name': {'first': 'Sara', 'last': 'Chen'}, 'salary': '60000'}]}, r"""$sup/right 15$$sup/center 15$$sup/left 15$

$for(baz/pairs)$
$it.key/alpha/right 4$. $^$$it.value$
$endfor$

+------+-----------+
$for(baz/pairs)$
$it.key/right 4 "| " " | "$$it.value/left 10 "" "|"$
+------+-----------+
$endfor$

|------------|------------|
$for(employee)$
$it.name.first/uppercase/left 10 "| "$$it.salary/right 10 " | " " |"$
$endfor$
|------------|------------|

""", r"""    a multiline  a multiline  a multiline
         string    string     string

   a. a
      b
   b. b
      c
      d

+------+-----------+
|    1 | a         |
|      | b         |
+------+-----------+
|    2 | b         |
|      | c         |
|      | d         |
+------+-----------+

|------------|------------|
| JOHN       |            |
| OMAR       |      30000 |
| SARA       |      60000 |
|------------|------------|
"""),  #260 (line in Coconut source)
    "comments": ({'foo': 3}, r"""$-- a comment
$--${foo} more comment
$$-- not a comment
a$-- comment
""", r"""$-- not a comment
a
"""),  #267 (line in Coconut source)
    "conditionals": ({'foo': 1,  #268 (line in Coconut source)
    'bar': None,  #269 (line in Coconut source)
    'baz': ['a', 'b'],  #270 (line in Coconut source)
    'bim': {'zub': 'sim'},  #271 (line in Coconut source)
    'sup': [{'biz': 'qux'}, {'sax': ''}]}, r"""${if(sup.sax)}
XXX
${else}
YYY
${endif}
${if(bar)}
BAR
${endif}
${if(bar)}BAR${endif}
${if(foo)}
FOO
${endif}
${if(baz)}
BAZ
${endif}
${if(bim)}
BIM
${endif}
${if(sup)}
SUP
${endif}
""", r"""YYY

FOO
BAZ
BIM
SUP
"""),  #299 (line in Coconut source)
    "indent": ({'foo': 'FOO1\nFOO2', 'bar': ['LINE1\n LINE2', 'LINE3\n LINE4']}, r"""$if(foo)$
   $foo$
$endif$
$for(bar)$
  $bar$
$endfor$

- $foo$
  $foo$ -
  $if(foo)$$foo$$endif$
""", r"""   FOO1
   FOO2
  LINE1
   LINE2
  LINE3
   LINE4

- FOO1
FOO2
  FOO1
FOO2 -
  FOO1
FOO2
"""),  #323 (line in Coconut source)
    "nested-loop": ({'pages': [{'subpages': [{'slug': 'subpage-1'}, {'slug': 'subpage-2'}],  #324 (line in Coconut source)
            'slug': 'page-1'},  #325 (line in Coconut source)
           {'subpages': [{'slug': 'subpage-1'}, {'slug': 'subpage-2'}],  #326 (line in Coconut source)
            'slug': 'page-2'}]}, r"""$-- see #15
$for(pages)$
/$pages.slug$
$for(pages.subpages)$
  /$pages.slug$/$pages.subpages.slug$
$endfor$
$endfor$
""", r"""/page-1
  /page-1/subpage-1
  /page-1/subpage-2
/page-2
  /page-2/subpage-1
  /page-2/subpage-2
"""),  #340 (line in Coconut source)
    "loop-in-object": ({'worksite': {'name': 'canyon',  #341 (line in Coconut source)
              'workers': [{'name': {'first': 'John', 'last': 'Doe'}},  #342 (line in Coconut source)
                          {'name': {'first': 'Omar', 'last': 'Smith'},  #343 (line in Coconut source)
                           'salary': '30000'},  #344 (line in Coconut source)
                          {'name': {'first': 'Sara', 'last': 'Chen'},  #345 (line in Coconut source)
                           'salary': '60000'}]}}, r"""${ for(worksite.workers) }
${it.name.last}, ${it.name.first}
${ endfor }
""", r"""Doe, John
Smith, Omar
Chen, Sara
"""),  #352 (line in Coconut source)
    "loop-in-partial": ({}, r"""$loop1()$

""", r"""(loop)
"""),  #356 (line in Coconut source)
    "space-in-loop": ({'employee': [{'name': {'first': 'John', 'last': 'Doe'}},  #357 (line in Coconut source)
              {'name': {'first': 'Omar', 'last': 'Smith'}, 'salary': '30000'},  #358 (line in Coconut source)
              {'name': {'first': 'Sara', 'last': 'Chen'}, 'salary': '60000'}]}, r"""$for(employee)$
$employee.name.first$

$endfor$
---
$for(nonexistent)$

$endfor$
---
""", r"""John

Omar

Sara

---
---
"""),  #376 (line in Coconut source)
    "final-newline": ({'employee': [{'name': 'John\n'}, {'name': 'Sara\n\n'}, {'name': 'Omar'}]}, r"""$for(employee)$
$employee.name$
$ endfor $
""", r"""John
Sara

Omar
"""),  #384 (line in Coconut source)
    "basic-with-braces": ({'employee': [{'name': {'first': 'John', 'last': 'Doe'}},  #385 (line in Coconut source)
              {'name': {'first': 'Omar', 'last': 'Smith'}, 'salary': '30000'},  #386 (line in Coconut source)
              {'name': {'first': 'Sara', 'last': 'Chen'}, 'salary': '60000'}]}, r"""${ for(employee) }
Hi, ${employee.name.first}. ${ if(employee.salary) }You make $$${ employee.salary }.${ else }No salary data.${ endif }
${ endfor }
""", r"""Hi, John. No salary data.
Hi, Omar. You make $30000.
Hi, Sara. You make $60000.
"""),  #393 (line in Coconut source)
    "elseif": ({'foo': 1,  #394 (line in Coconut source)
    'bar': None,  #395 (line in Coconut source)
    'baz': ['a', 'b'],  #396 (line in Coconut source)
    'bim': {'zub': 'sim'},  #397 (line in Coconut source)
    'sup': [{'biz': 'qux'}, {'sax': ''}]}, r"""$if(sup.sax)$
XXX
$elseif(baz)$
YYY
$else$
ZZZ
$endif$

$if(sup.sax)$
XXX
$elseif(baz.nonexist)$
YYY
$elseif(sup.sax)$
ZZZ
$else$
WWW
$endif$
""", r"""YYY

WWW
"""),  #418 (line in Coconut source)
    "numbers": ({'m': 5, 'n': 7.3}, r"""$m$ and $n$
""", r"""5 and 7.3
""")}  #421 (line in Coconut source)

# the templates that those include
_partials = {  #425 (line in Coconut source)
    "bad.txt": 'partial\n$with syntax error\n',  #426 (line in Coconut source)
    "boilerplate.txt": 'BOILERPLATE\nHERE\n\n',  #427 (line in Coconut source)
    "enum.txt": '$it.key/alpha/uppercase$.  $^$$it.value$\n\n',  #428 (line in Coconut source)
    "inparens.txt": '($it$)\n',  #429 (line in Coconut source)
    "loop1.txt": '$loop2()$\n',  #430 (line in Coconut source)
    "loop2.txt": '$loop1()$\n',  #431 (line in Coconut source)
    "name.tex": '\\name{$it.name.first$}{$it.name.last$}\n',  #432 (line in Coconut source)
    "name.txt": '$it.name.first:inparens()$ $it.name.last$\n',  #433 (line in Coconut source)
    "partial_foo.txt": 'Hello\n$if(foo)$\n$foo$\n$endif$\n'}  #434 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _compiled(text: str, path: str="") -> T.Any:  #438 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateWith)(lambda name: _partials[name.split("/")[-1]], path, text)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #438 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def _render(text: str, values: T.Any, limit: T.Any=nothing) -> str:  #442 (line in Coconut source)
    return _coconut_tail_call_of(render)(limit, renderTemplate(_compiled(text).x, values))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #442 (line in Coconut source)


@pytest.mark.parametrize("name", _examples)  #446 (line in Coconut source)
def test_examples(name):  #447 (line in Coconut source)
    values, template, expected = _examples[name]  #448 (line in Coconut source)
    assert render(  #449 (line in Coconut source)
        nothing, renderTemplate(_compiled(template, f"test/{name}.txt").x, values)  #450 (line in Coconut source)
        ) == expected  #451 (line in Coconut source)



def test_files(tmp_path):  #454 (line in Coconut source)
    consume(  #455 (line in Coconut source)
        ((tmp_path / name).write_text(text, encoding="utf-8")  #456 (line in Coconut source)
        for name, text in _partials.items()))  #457 (line in Coconut source)
    path = str(tmp_path / "main.txt")  #459 (line in Coconut source)
    people = {"who": [{"name": {"first": "J\u00f6n", "last": "Doe"}},]}  #460 (line in Coconut source)
    found: T.Any = unIO(applyTemplate(path, "$who:name()$", people))  #461 (line in Coconut source)
    assert render(nothing, found.x) == "(J\u00f6n) Doe"  #462 (line in Coconut source)
    (tmp_path / "main.txt").write_text("$who:name.tex()$", encoding="utf-8")  #463 (line in Coconut source)
    template: T.Any = unIO(compileTemplateFile(path))  #464 (line in Coconut source)
    assert render(nothing, renderTemplate(template.x, people)) == "\\name{J\u00f6n}{Doe}"  #465 (line in Coconut source)
    assert unIO(getPartial(path)) == "$who:name.tex()$"  #466 (line in Coconut source)



def test_errors():  #469 (line in Coconut source)
    cases = [(  #470 (line in Coconut source)
            "",  #472 (line in Coconut source)
            "$if(x$and$endif$",  #473 (line in Coconut source)
            "(line 1, column 6):\nunexpected \"$\"\nexpecting \".\", \"/\" or \")\""), (  #474 (line in Coconut source)
            "foobar.txt",  #477 (line in Coconut source)
            "$sep$",  #478 (line in Coconut source)
            "\"foobar.txt\" (line 1, column 5):\nunexpected \"$\"\n"  #479 (line in Coconut source)
            + "expecting letter or digit or \"()\""), (  #480 (line in Coconut source)
            "foobar.txt",  #483 (line in Coconut source)
            "$foo/nope$",  #484 (line in Coconut source)
            "\"foobar.txt\" (line 1, column 10):\nunexpected \"$\"\n"  #485 (line in Coconut source)
            + "expecting letter, letter or digit or \"()\"\nUnknown pipe nope"), (  #486 (line in Coconut source)
            "foobar.txt",  #489 (line in Coconut source)
            "$foo/left$",  #490 (line in Coconut source)
            "\"foobar.txt\" (line 1, column 10):\nunexpected \"$\"\n"  #491 (line in Coconut source)
            + "expecting letter, integer parameter for pipe, letter or digit or \"()\""), (  #492 (line in Coconut source)
            "foobar.txt",  #495 (line in Coconut source)
            "$foo/left a$",  #496 (line in Coconut source)
            "\"foobar.txt\" (line 1, column 11):\nunexpected \"a\"\n"  #497 (line in Coconut source)
            + "expecting integer parameter for pipe"), (  #498 (line in Coconut source)
            "test/foobar.txt",  #501 (line in Coconut source)
            "$bad()$",  #502 (line in Coconut source)
            "\"test/bad.txt\" (line 2, column 7):\nunexpected \"s\"\nexpecting \"$\"")]  #503 (line in Coconut source)
    assert [_compiled(text, path) for path, text, _ in cases] == [  #506 (line in Coconut source)
        Left(message) for _, _, message in cases]  #507 (line in Coconut source)



def test_breaking():  #511 (line in Coconut source)
    assert _render(  #512 (line in Coconut source)
        "not breakable and$~$ this is breakable\nok? $foo$$~$", {"foo": "42"}, Just(10)  #513 (line in Coconut source)
        ) == "not breakable and\nthis is\nbreakable\nok? 42"  #514 (line in Coconut source)
    words = hsep("hello this is a test of the wrapping".split())  #515 (line in Coconut source)
    assert _render("$foo/nowrap$\n$foo$", {"foo": words}, Just(10)) == (  #516 (line in Coconut source)
        "hello this is a test of the wrapping\nhello this\nis a test\nof the\nwrapping")  #517 (line in Coconut source)



def test_pipes():  #521 (line in Coconut source)
    numbers = {"one": 1, "twentysix": 26, "twentyseven": 27, "zero": 0}  #522 (line in Coconut source)
    assert _render(  #523 (line in Coconut source)
        "$one/alpha$ $twentysix/alpha$ $twentyseven/alpha$ $zero/alpha$", numbers  #524 (line in Coconut source)
        ) == "a z a 0"  #525 (line in Coconut source)
    assert _render("$x/reverse$ $x/length$ $y/reverse[,]$", {"x": "abc", "y": [1, 2]}) == (  #526 (line in Coconut source)
        "cba 3 2,1")  #527 (line in Coconut source)
    assert _render("$n/roman$ $m/roman$", {"n": 3999, "m": 4000}) == "mmmcmxcix 4000"  #529 (line in Coconut source)



def test_getVariables():  #532 (line in Coconut source)
    cases = [  #533 (line in Coconut source)
        ("$b$$a$$if(foo.bar)$$b$$else$$baz$$endif$", ["b", "a", "foo.bar", "baz"]), (  #534 (line in Coconut source)
            "$for(employee)$$employee.name$: $it.salary$ $company$"  #536 (line in Coconut source)
            + "$sep$$separator$$endfor$",  #537 (line in Coconut source)
            ["employee", "company", "separator"]),  #538 (line in Coconut source)
        ("$items[, ]$", ["items",]),  #540 (line in Coconut source)
        ("$for(a)$$for(a.b)$$it$$a.c$$x$$endfor$$endfor$", ["a", "x"]),  #541 (line in Coconut source)
        ("$it$", ["it",])]  #542 (line in Coconut source)
    assert [getVariables(_compiled(text).x) for text, _ in cases] == [  #544 (line in Coconut source)
        names for _, names in cases]  #545 (line in Coconut source)



def test_contexts():  #549 (line in Coconut source)
    context = toContext({"s": "x", "xs": ["a", "b"], "b": True, "none": None, "n": 1.5})  #550 (line in Coconut source)
    assert lookupContext(str, "s", context) == Just("x")  #551 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #552 (line in Coconut source)
    assert lookupContext(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0], "xs", context) == Just(["a", "b"])  #552 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #553 (line in Coconut source)
    assert lookupContext(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_1], "s", context) == Just(["x",])  #553 (line in Coconut source)
    assert lookupContext(str, "b", context) == nothing  #554 (line in Coconut source)
    assert lookupContext(str, "missing", context) == nothing  #555 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #556 (line in Coconut source)
    assert fromVal(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_2], ListVal([BoolVal(True),])) == nothing  #556 (line in Coconut source)
    assert json.loads(encode(context)) == {  #557 (line in Coconut source)
        "s": "x", "xs": ["a", "b"], "b": True, "none": None, "n": "1.5"}  #558 (line in Coconut source)
    assert decode(Context, encode(context)) == Just(context)  #560 (line in Coconut source)
    assert toVal(toJSON([1.0, "a"])) == toVal([1, "a"])  #561 (line in Coconut source)
    assert toContext("x") == Context({})  #562 (line in Coconut source)
    more = Context({"s": toVal("y"), "z": NullVal()}).__mappend__(context)  #563 (line in Coconut source)
    assert lookupContext(str, "s", more) == Just("y")  #564 (line in Coconut source)



def test_templates():  #567 (line in Coconut source)
    assert _compiled("$-- hi") == Right(Empty())  #568 (line in Coconut source)
    template = _compiled("a $if(x)$b$endif$ $y.z/left 3$").x  #569 (line in Coconut source)
    assert readMaybe(show(template), Template) == Just(template)  #570 (line in Coconut source)
    long = "".join([f"$x${i}" for i in range(3000)])  #571 (line in Coconut source)
    assert _render(long, {"x": "-"}) == "".join([f"-{i}" for i in range(3000)])  #572 (line in Coconut source)
