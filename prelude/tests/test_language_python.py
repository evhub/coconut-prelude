#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd26ed166

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_language_python.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.Python: what's parsed is compared with Python's own ast
module, by printing it and parsing that again.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import ast  #6 (line in Coconut source)
import importlib  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

from prelude import compare  #12 (line in Coconut source)
from prelude import show  #12 (line in Coconut source)
from prelude.base.types import GT  #13 (line in Coconut source)
from prelude.base.types import LT  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Language.Python import Version2  #14 (line in Coconut source)
from prelude.Language.Python import Version3  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Python.Common")  # NOQA (much of it is tested)  #15 (line in Coconut source)
from prelude.Language.Python.Common import *  # NOQA (much of it is tested)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (much of it is tested)  #15 (line in Coconut source)
from prelude.Language.Python.Common.StringEscape import unescapeRawString  #16 (line in Coconut source)
from prelude.Language.Python.Common.StringEscape import unescapeString  #16 (line in Coconut source)

v3 = Version3  #18 (line in Coconut source)
v2 = Version2  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _dump(source: str) -> str:  #22 (line in Coconut source)
    return _coconut_tail_call_of(ast.dump)(ast.parse(source))  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dump)  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _printed(source: str, version: T.Any=v3) -> str:  #25 (line in Coconut source)
    """A program, parsed and printed."""  #26 (line in Coconut source)
    return _coconut_tail_call_of(prettyText)(version.parseModule(source, "test").x[0])  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printed)  #25 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _problem(source: str, version: T.Any=v3) -> str:  #30 (line in Coconut source)
    """What's wrong with a program."""  #31 (line in Coconut source)
    return _coconut_tail_call_of(prettyText)(version.parseModule(source, "test").x)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem)  #30 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _bare(source: str, version: T.Any=v3) -> T.Any:  #35 (line in Coconut source)
    """An expression's tree, without where things are."""  #36 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), version.parseExpr(source, "test").x[0])  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bare)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _var(name: str) -> Expr[T.Any]:  #40 (line in Coconut source)
    return _coconut_tail_call_of(Var)(Ident(name, ()), ())  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_var)  #40 (line in Coconut source)


STATEMENTS = [  #43 (line in Coconut source)
    "x = 1",  #44 (line in Coconut source)
    "x = y = z",  #45 (line in Coconut source)
    "x, = y, *z = f()",  #46 (line in Coconut source)
    "x += 1; y -= 2; z *= 3; a /= 4; b //= 5; c %= 6; d **= 7; e @= 8",  #47 (line in Coconut source)
    "x &= 1; x |= 2; x ^= 3; x <<= 4; x >>= 5",  #48 (line in Coconut source)
    "x: int",  #49 (line in Coconut source)
    "x: int = 5",  #50 (line in Coconut source)
    "self.x[0]: List[int] = yield",  #51 (line in Coconut source)
    "del x, y[0], z.w",  #52 (line in Coconut source)
    "del x,",  #53 (line in Coconut source)
    "pass",  #54 (line in Coconut source)
    "import a.b.c as d, e",  #55 (line in Coconut source)
    "from . import x",  #56 (line in Coconut source)
    "from .... import x",  #57 (line in Coconut source)
    "from ...a.b import (x as y, z,)",  #58 (line in Coconut source)
    "from a import *",  #59 (line in Coconut source)
    "global x, y",  #60 (line in Coconut source)
    "assert x, 'message'",  #61 (line in Coconut source)
    "if x: y\nelif z:\n  w\n\n  # comment\n  q\nelse: r",  #62 (line in Coconut source)
    "while x:\n\tbreak\nelse:\n\tcontinue",  #63 (line in Coconut source)
    "for x in y: z",  #64 (line in Coconut source)
    "for x, in y:\n    z\nelse:\n  w",  #65 (line in Coconut source)
    "for x, *y in *z, w: q",  #66 (line in Coconut source)
    "for (x, y) in z: w",  #67 (line in Coconut source)
    "try: x\nexcept: y",  #68 (line in Coconut source)
    "try: x\nexcept A: y\nexcept (B, C) as e: z\nelse: w\nfinally: q",  #69 (line in Coconut source)
    "try:\n  x\nfinally:\n  y",  #70 (line in Coconut source)
    "raise",  #71 (line in Coconut source)
    "try: raise x\nexcept: raise x from y",  #72 (line in Coconut source)
    "with x: y",  #73 (line in Coconut source)
    "with x as y, z as (w, q), r: s",  #74 (line in Coconut source)
    "class A: x = 1",  #75 (line in Coconut source)
    "class A(): x = 1",  #76 (line in Coconut source)
    "class A(B, *C, metaclass=D, **E):\n  'docs'\n  def f(self): pass",  #77 (line in Coconut source)
    "def f(): return",  #78 (line in Coconut source)
    "def f(x, y=1, *args, z, w=2, **kw) -> x: return x, *y",  #79 (line in Coconut source)
    "def f(x: int, y: str = 'a', *args: int, **kw: str): yield x",  #80 (line in Coconut source)
    "def f(x, *, y): yield from x",  #81 (line in Coconut source)
    "def f(x, /, y, *, z): x = yield y, *z",  #82 (line in Coconut source)
    "@a\n@b.c\n@d()\n@e(1, x=2)\ndef f(): nonlocal_ = 1",  #83 (line in Coconut source)
    "def f():\n  x = 1\n  def g():\n    nonlocal x\n",  #84 (line in Coconut source)
    "@a\nclass B:\n  @c\n  async def d(self): pass",  #85 (line in Coconut source)
    "async def f(x):\n  async with x as y: z\n  async for x in y: z\n  else: w\n  await x\n"  #86 (line in Coconut source)
    + "  return [await y(1).z async for x in y if await z]",  #87 (line in Coconut source)
    "if (x := f()): y",  #88 (line in Coconut source)
    "while x := f(1, y := 2): z[(q := 3)]",  #89 (line in Coconut source)
    "x = '''a\nb''' \\\n  + '''c\\'''d'''",  #90 (line in Coconut source)
    "def f():\n  '''docs\nmore docs\n    '''\n  return '''x\n  y'''",  #91 (line in Coconut source)
    "if x:\n  if y:\n    if z:\n      w\nq",  #92 (line in Coconut source)
    "x = [\n1,\n    2,\n# comment\n  3]\ny"]  #93 (line in Coconut source)

EXPRESSIONS = [  #96 (line in Coconut source)
    "x",  #97 (line in Coconut source)
    "None",  #98 (line in Coconut source)
    "True",  #99 (line in Coconut source)
    "...",  #100 (line in Coconut source)
    "1",  #101 (line in Coconut source)
    "0x_ff",  #102 (line in Coconut source)
    "0o17",  #103 (line in Coconut source)
    "0b1_01",  #104 (line in Coconut source)
    "00",  #105 (line in Coconut source)
    "1_000",  #106 (line in Coconut source)
    "1.5",  #107 (line in Coconut source)
    "1.",  #108 (line in Coconut source)
    ".5e-3",  #109 (line in Coconut source)
    "1e10",  #110 (line in Coconut source)
    "3j",  #111 (line in Coconut source)
    "1.5J",  #112 (line in Coconut source)
    "1_0.0_1e1_0",  #113 (line in Coconut source)
    "1 .real",  #114 (line in Coconut source)
    "1..real",  #115 (line in Coconut source)
    "'a'",  #116 (line in Coconut source)
    "'' 'b'",  #117 (line in Coconut source)
    '"a" "b"',  #118 (line in Coconut source)
    "rb'a\\b' b'c' Br'd'",  #119 (line in Coconut source)
    "u'a' u''",  #120 (line in Coconut source)
    "f'{x}' rf'{y}'",  #121 (line in Coconut source)
    "'a\\'b\\\nc'",  #122 (line in Coconut source)
    "'''a''b'''",  #123 (line in Coconut source)
    '"""a\\""""',  #124 (line in Coconut source)
    "()",  #125 (line in Coconut source)
    "(x)",  #126 (line in Coconut source)
    "(x,)",  #127 (line in Coconut source)
    "(x, y)",  #128 (line in Coconut source)
    "x, y",  #129 (line in Coconut source)
    "x,",  #130 (line in Coconut source)
    "[]",  #131 (line in Coconut source)
    "[x]",  #132 (line in Coconut source)
    "[x,]",  #133 (line in Coconut source)
    "[x, *y]",  #134 (line in Coconut source)
    "[(x, y)]",  #135 (line in Coconut source)
    "{}", "{x: y}", "{x: y, **z, 'a': 1,}", "{**x}", "{x}", "{x, y,}", "{*x, y}",  #136 (line in Coconut source)
    "(x for x in y)", "[x for x, y in z if x if y for w in x]",  #137 (line in Coconut source)
    "{x for x in y}", "{x: y for x, y in z}", "[x for x in (lambda: y)]",  #138 (line in Coconut source)
    "[x for x in y if (lambda: z)]",  #139 (line in Coconut source)
    "(x, *y)",  #140 (line in Coconut source)
    "[y := 1, y]",  #141 (line in Coconut source)
    "{y := 1}",  #142 (line in Coconut source)
    "(y := 1)",  #143 (line in Coconut source)
    "f(y := 1)",  #144 (line in Coconut source)
    "[z for x in y if (z := x)]",  #145 (line in Coconut source)
    "x.y.z",  #146 (line in Coconut source)
    "x[0]",  #147 (line in Coconut source)
    "x[0, 1]",  #148 (line in Coconut source)
    "x[0,]",  #149 (line in Coconut source)
    "x[1:2]",  #150 (line in Coconut source)
    "x[:]",  #151 (line in Coconut source)
    "x[::]",  #152 (line in Coconut source)
    "x[1:2:3, ...]",  #153 (line in Coconut source)
    "x[::2, 1:]",  #154 (line in Coconut source)
    "x[:, None]", "x[lambda: y]", "x[a if b else c:d]",  #155 (line in Coconut source)
    "f()",  #156 (line in Coconut source)
    "f(x)",  #157 (line in Coconut source)
    "f(x,)",  #158 (line in Coconut source)
    "f(x, *y, z, *w, a=b, *c, **d, e=f, **g)",  #159 (line in Coconut source)
    "f(x for x in y)",  #160 (line in Coconut source)
    "f(*x, *y)",  #161 (line in Coconut source)
    "f(a=(yield))",  #162 (line in Coconut source)
    "x + y - z",  #163 (line in Coconut source)
    "x + (y - z)",  #164 (line in Coconut source)
    "x * y / z // w % q @ r",  #165 (line in Coconut source)
    "-x ** -y ** z",  #166 (line in Coconut source)
    "(-x) ** y",  #167 (line in Coconut source)
    "+~-x",  #168 (line in Coconut source)
    "x << y >> z & a ^ b | c",  #169 (line in Coconut source)
    "not x",  #170 (line in Coconut source)
    "not not x and y or z",  #171 (line in Coconut source)
    "x and y and z",  #172 (line in Coconut source)
    "x or (y and z)",  #173 (line in Coconut source)
    "x < y <= z",  #174 (line in Coconut source)
    "x == y != z",  #175 (line in Coconut source)
    "x is y",  #176 (line in Coconut source)
    "x is not y",  #177 (line in Coconut source)
    "x in y",  #178 (line in Coconut source)
    "x not in y",  #179 (line in Coconut source)
    "not x in y",  #180 (line in Coconut source)
    "(x < y) < z",  #181 (line in Coconut source)
    "x if y else z", "x if y else z if w else q", "(x if y else z) if w else q",  #182 (line in Coconut source)
    "lambda: x",  #183 (line in Coconut source)
    "lambda x, *y, z=1, **w: x",  #184 (line in Coconut source)
    "lambda *, x: x",  #185 (line in Coconut source)
    "lambda x, /: x",  #186 (line in Coconut source)
    "lambda x: lambda y: x, y",  #187 (line in Coconut source)
    "λ + été"]  #188 (line in Coconut source)


@pytest.mark.parametrize("source", STATEMENTS)  #192 (line in Coconut source)
@_coconut_lazy_annotated  #193 (line in Coconut source)
def test_statements(source: str) -> None:  #193 (line in Coconut source)
    # Python only lets some of these be inside of a function.
    assert _dump(_printed(source)) == _dump(source)  #195 (line in Coconut source)
    again = _printed(source)  #196 (line in Coconut source)
    assert _printed(again) == again  #197 (line in Coconut source)



@pytest.mark.parametrize("source", EXPRESSIONS)  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
def test_expressions(source: str) -> None:  #201 (line in Coconut source)
    printed = prettyText(v3.parseExpr(source, "test").x[0])  #202 (line in Coconut source)
    assert _dump(printed) == _dump(source)  #203 (line in Coconut source)



@pytest.mark.parametrize("name", [  #206 (line in Coconut source)
    "bisect",  #207 (line in Coconut source)
    "colorsys",  #208 (line in Coconut source)
    "fnmatch",  #209 (line in Coconut source)
    "heapq",  #210 (line in Coconut source)
    "json.decoder",  #211 (line in Coconut source)
    "sched",  #212 (line in Coconut source)
    "shlex",  #213 (line in Coconut source)
    "string",  #214 (line in Coconut source)
    "textwrap"])  #215 (line in Coconut source)
@_coconut_lazy_annotated  #217 (line in Coconut source)
def test_standard_library(name: str) -> None:  #217 (line in Coconut source)
    source = open(("" if (__coconut_none_coalesce_0__ := importlib.import_module(name).__file__) is None else __coconut_none_coalesce_0__), encoding="utf-8").read()  # NOQA (only read)  #218 (line in Coconut source)
    assert _dump(_printed(source)) == _dump(source)  #219 (line in Coconut source)



def test_printing() -> None:  #222 (line in Coconut source)
    assert _printed("if x: y=1\nelse:\n  f(x,y = 2)[1:2] # comment") == (  #223 (line in Coconut source)
        "if x:\n    y = 1\nelse:\n    f(x, y=2)[1:2]")  #224 (line in Coconut source)
    assert _printed("def f(x:int=1,*,y): return x if y else {1:2}") == (  #226 (line in Coconut source)
        "def f(x:int =1, *, y):\n    return x if y else {1: 2}")  #227 (line in Coconut source)
    assert _printed("@f(1)\nasync def g()->x:\n  async with a as b: pass") == (  #229 (line in Coconut source)
        "@f(1)\nasync def g() -> x:\n    async with a as b:\n        pass")  #230 (line in Coconut source)
    assert _printed("") == ""  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_printing)  #222 (line in Coconut source)


def test_trees() -> None:  #235 (line in Coconut source)
    assert _bare("x + 1") == BinaryOp(Plus(()), _var("x"), Int(1, "1", ()), ())  #236 (line in Coconut source)
    assert _bare("await f(1)") == Await(  #237 (line in Coconut source)
        Call(_var("f"), [ArgExpr(Int(1, "1", ()), ()),], ()), ())  #238 (line in Coconut source)
    assert _bare("x[1:, 2]") == SlicedExpr(  #240 (line in Coconut source)
        _var("x"), [  #241 (line in Coconut source)
            SliceProper(Just(Int(1, "1", ())), nothing, nothing, ()),  #243 (line in Coconut source)
            SliceExpr(Int(2, "2", ()), ())], ())  #244 (line in Coconut source)
    assert _bare("x[::]") == SlicedExpr(  #248 (line in Coconut source)
        _var("x"), [SliceProper(nothing, nothing, Just(nothing), ()),], ())  #249 (line in Coconut source)
    assert _bare("x[1, 2]") == Subscript(  #251 (line in Coconut source)
        _var("x"), Tuple([Int(1, "1", ()), Int(2, "2", ())], ()), ())  #252 (line in Coconut source)
    assert _bare("x not in y") == BinaryOp(NotIn(()), _var("x"), _var("y"), ())  #254 (line in Coconut source)
    assert show(_bare("x")) == (  #255 (line in Coconut source)
        'Var {var_ident = Ident {ident_string = "x", ident_annot = ()}, expr_annot = ()}')  #256 (line in Coconut source)
    assert (compare)(_bare("x"), _bare("y")) == LT()  #258 (line in Coconut source)
    assert (compare)(_bare("x"), _bare("a")) == GT()  #259 (line in Coconut source)
    assert annot((fmap)(const(7), _bare("x"))) == 7  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trees)  #235 (line in Coconut source)


def test_making_a_program() -> None:  #263 (line in Coconut source)
    square = Fun(  #264 (line in Coconut source)
        Ident("square", ()),  #265 (line in Coconut source)
        [Param(Ident("x", ()), nothing, nothing, ()),],  #266 (line in Coconut source)
        nothing,  #267 (line in Coconut source)
        [Return(Just(BinaryOp(Multiply(()), _var("x"), _var("x"), ())), ()),], ())  #268 (line in Coconut source)
    scope: T.Any = {}  #271 (line in Coconut source)
    exec(prettyText(Module([square,])), scope)  # NOQA (a program that was just made)  #272 (line in Coconut source)
    assert scope["square"](7) == 49  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making_a_program)  #263 (line in Coconut source)


def test_spans() -> None:  #276 (line in Coconut source)
    e, comments = T.cast(T.Any, v3.parseExpr("f(x,\n  y.z) # hello", "a.py").x)  #277 (line in Coconut source)
    assert annot(e) == SpanMultiLine("a.py", 1, 1, 2, 6)  #278 (line in Coconut source)
    assert annot(e.call_fun) == SpanPoint("a.py", 1, 1)  #279 (line in Coconut source)
    assert annot(e.call_args[1]) == SpanCoLinear("a.py", 2, 3, 5)  #280 (line in Coconut source)
    assert comments == [CommentToken(SpanCoLinear("a.py", 2, 8, 14), "# hello"),]  #281 (line in Coconut source)
    assert prettyText(annot(e)) == "a.py: (1,1)-(2,6)"  #282 (line in Coconut source)
    assert prettyText(annot(e.call_fun)) == "a.py: (1,1)"  #283 (line in Coconut source)
    program = T.cast(  #284 (line in Coconut source)
        T.Any, v3.parseModule("x: int = 5\nif a:\n\tb\nelif c: d\n", "a.py").x[0])  #285 (line in Coconut source)
    assert [annot(s) for s in program.module_stmts] == [  #287 (line in Coconut source)
        SpanCoLinear("a.py", 1, 1, 10), SpanMultiLine("a.py", 2, 1, 4, 9)]  #288 (line in Coconut source)
    assert annot(program.module_stmts[1].cond_guards[0][1][0]) == SpanPoint("a.py", 3, 9)  #290 (line in Coconut source)
    assert getSpan(program) == SpanMultiLine("a.py", 1, 1, 4, 9)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spans)  #276 (line in Coconut source)


@pytest.mark.parametrize("source, problem", [  #294 (line in Coconut source)
    ("x = = 1", "test: (1,5) unexpected token: ="),  #295 (line in Coconut source)
    ("f(x", "test: (1,4) unexpected token: end of line"),  #296 (line in Coconut source)
    ("if x:\ny", "test: (1,6) unexpected token: end of line"),  #297 (line in Coconut source)
    ("x\n  y", "test: (2,3) unexpected token: indentation"),  #298 (line in Coconut source)
    ("if x:\n    y\n  z", "test: (3,3) indentation error"),  #299 (line in Coconut source)
    ("x ? y", "test: (1,3) unexpected character: ?"),  #300 (line in Coconut source)
    ("x = 'abc", "test: (1,5) unexpected character: '"),  #301 (line in Coconut source)
    ("(x]", "test: (1,3) Lexical error ! unmatched closing paren"),  #302 (line in Coconut source)
    ("x)", "test: (1,2) Lexical error ! unmatched closing paren"), (  #303 (line in Coconut source)
        "f(x=1, y)",  #305 (line in Coconut source)
        "test: (1,8) a positional argument must not follow a keyword argument"), (  #306 (line in Coconut source)
        "f(**x, y)",  #309 (line in Coconut source)
        "test: (1,8) an **argument must not be followed by any other arguments"), (  #310 (line in Coconut source)
        "f(**x, *y)",  #313 (line in Coconut source)
        "test: (1,8)-(1,9) an **argument must not be followed by any other arguments"), (  #314 (line in Coconut source)
        "def f(*x, *y): z",  #317 (line in Coconut source)
        "test: (1,11)-(1,12) there must not be two *parameters in a parameter list"), (  #318 (line in Coconut source)
        "def f(**x, y): z",  #321 (line in Coconut source)
        "test: (1,12) a **parameter must not be followed by any other parameters"), (  #322 (line in Coconut source)
        "def f(/, x): z",  #325 (line in Coconut source)
        "test: (1,7) a / must not be first, or follow another / or a *parameter"), (  #326 (line in Coconut source)
        "def f(x, /, y, /): z",  #329 (line in Coconut source)
        "test: (1,16) a / must not be first, or follow another / or a *parameter"),  #330 (line in Coconut source)
    # The first problem is the one that's found, whichever kind it is:
    ("x = = ?", "test: (1,5) unexpected token: ="),  #333 (line in Coconut source)
    ("print x", "test: (1,7) unexpected token: identifier: x")])  #334 (line in Coconut source)
@_coconut_lazy_annotated  #336 (line in Coconut source)
def test_problems(source: str, problem: str) -> None:  #336 (line in Coconut source)
    assert _problem(source) == problem  #337 (line in Coconut source)



def test_statements_and_expressions() -> None:  #340 (line in Coconut source)
    assert [*map(prettyText, v3.parseStmt("x; y = 1\n", "test").x[0]),] == ["x", "y = 1"]  #341 (line in Coconut source)
    assert v3.parseStmt("\n", "test") == Right(([], []))  #342 (line in Coconut source)
    assert (isinstance)(v3.parseStmt("x\ny\n", "test"), Left)  #343 (line in Coconut source)
    assert (isinstance)(v3.parseExpr("x = 1", "test"), Left)  #344 (line in Coconut source)
    assert v3.parseExpr("", "test").x == UnexpectedToken(EOFToken(SpanEmpty()))  #345 (line in Coconut source)


# Python 2:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statements_and_expressions)  #340 (line in Coconut source)


@pytest.mark.parametrize("source, printed", [  #351 (line in Coconut source)
    ("print", "print"),  #352 (line in Coconut source)
    ("print x, y", "print x, y"),  #353 (line in Coconut source)
    ("print x,", "print x,"),  #354 (line in Coconut source)
    ("print >>f, x", "print >> f, x"),  #355 (line in Coconut source)
    ("print (x)", "print (x)"),  #356 (line in Coconut source)
    ("exec x", "exec x"),  #357 (line in Coconut source)
    ("exec x in y", "exec x in y"),  #358 (line in Coconut source)
    ("exec x in y, z", "exec x in y, z"),  #359 (line in Coconut source)
    ("raise A, 'b', c", "raise A, 'b', c"),  #360 (line in Coconut source)
    ("raise A, 'b'", "raise A, 'b'"),  #361 (line in Coconut source)
    ("raise A", "raise A"),  #362 (line in Coconut source)
    ("try: x\nexcept A, e: y", "try:\n    x\nexcept A as e:\n    y"), (  #363 (line in Coconut source)
        "def f(x, (y, (z,)), w=1, *a, **k): pass",  #365 (line in Coconut source)
        "def f(x, (y, (z,)), w=1, *a, **k):\n    pass"),  #366 (line in Coconut source)
    ("`x, y` <> 0777L", "`x, y` <> 0777L"),  #368 (line in Coconut source)
    ("[x for x in 1, 2 if x]", "[x for x in 1, 2 if x]"),  #369 (line in Coconut source)
    ("x[..., 1:2]", "x[..., 1:2]"),  #370 (line in Coconut source)
    ("None = nonlocal", "None = nonlocal"),  #371 (line in Coconut source)
    ("class A(B, C): pass", "class A(B, C):\n    pass"),  #372 (line in Coconut source)
    ("x = ur'a' U'b'", "x = ur'a' U'b'"),  #373 (line in Coconut source)
    ("from .. import x", "from .. import x"),  #374 (line in Coconut source)
    ("{x: y for x in z if lambda: w}", "{x: y for x in z if lambda: w}")])  #375 (line in Coconut source)
@_coconut_lazy_annotated  #377 (line in Coconut source)
def test_python_2(source: str, printed: str) -> None:  #377 (line in Coconut source)
    assert _printed(source, v2) == printed  #378 (line in Coconut source)
    assert _printed(printed, v2) == printed  #379 (line in Coconut source)



def test_python_2_numbers() -> None:  #382 (line in Coconut source)
    assert _bare("017", v2) == Int(15, "017", ())  #383 (line in Coconut source)
    assert _bare("017L", v2) == LongInt(15, "017L", ())  #384 (line in Coconut source)
    assert _bare("0xFFl", v2) == LongInt(255, "0xFFl", ())  #385 (line in Coconut source)
    assert _bare("0", v2) == Int(0, "0", ())  #386 (line in Coconut source)
    assert _bare("0b11", v2) == Int(3, "0b11", ())  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_python_2_numbers)  #382 (line in Coconut source)


@pytest.mark.parametrize("source, problem", [(  #390 (line in Coconut source)
        "f(*x, *y)",  #392 (line in Coconut source)
        "test: (1,7)-(1,8) there must not be two *arguments in an argument list"),  #393 (line in Coconut source)
    ("f(*x, y)", "test: (1,7) a positional argument must not follow a *argument"), (  #395 (line in Coconut source)
        "f(**x, y=1)",  #397 (line in Coconut source)
        "test: (1,8)-(1,10) an **argument must not be followed by any other arguments"),  #398 (line in Coconut source)
    ("x = *y", "test: (1,5) unexpected token: *"),  #400 (line in Coconut source)
    ("def f() -> x: y", "test: (1,9)-(1,10) unexpected token: ->")])  #401 (line in Coconut source)
@_coconut_lazy_annotated  #403 (line in Coconut source)
def test_python_2_problems(source: str, problem: str) -> None:  #403 (line in Coconut source)
    assert _problem(source, v2) == problem  #404 (line in Coconut source)


# Tokens:



def test_tokens() -> None:  #410 (line in Coconut source)
    tokens: T.Any = v3.lex("if x:\n  y = 'a' # b\n", "t").x  #411 (line in Coconut source)
    assert [*map(debugTokenString, tokens),] == [  #412 (line in Coconut source)
        "IfToken t: (1,1)-(1,2)",  #413 (line in Coconut source)
        "IdentifierToken t: (1,4) x",  #414 (line in Coconut source)
        "ColonToken t: (1,5)",  #415 (line in Coconut source)
        "IndentToken t: (2,3)",  #416 (line in Coconut source)
        "IdentifierToken t: (2,3) y",  #417 (line in Coconut source)
        "AssignToken t: (2,5)",  #418 (line in Coconut source)
        "StringToken t: (2,7)-(2,9) 'a'",  #419 (line in Coconut source)
        "CommentToken t: (2,11)-(2,13) # b",  #420 (line in Coconut source)
        "NewlineToken t: (2,14)",  #421 (line in Coconut source)
        "DedentToken"]  #422 (line in Coconut source)
    assert [*map(tokenString, tokens),] == [  #424 (line in Coconut source)
        "if",  #425 (line in Coconut source)
        "x",  #426 (line in Coconut source)
        ":",  #427 (line in Coconut source)
        "",  #428 (line in Coconut source)
        "y",  #429 (line in Coconut source)
        "=",  #430 (line in Coconut source)
        "'a'",  #431 (line in Coconut source)
        "# b",  #432 (line in Coconut source)
        "",  #433 (line in Coconut source)
        ""]  #434 (line in Coconut source)
    assert [*map(classifyToken, tokens),] == [  #436 (line in Coconut source)
        Keyword(),  #437 (line in Coconut source)
        Identifier(),  #438 (line in Coconut source)
        Punctuation(),  #439 (line in Coconut source)
        Layout(),  #440 (line in Coconut source)
        Identifier(),  #441 (line in Coconut source)
        Assignment(),  #442 (line in Coconut source)
        String(),  #443 (line in Coconut source)
        Comment(), Layout(), Layout()]  #444 (line in Coconut source)
    assert hasLiteral(tokens[1]) and not hasLiteral(tokens[0])  #446 (line in Coconut source)
    assert (  #447 (line in Coconut source)
        prettyText(StringToken(SpanEmpty(), "'abcdefghijkl'"))  #448 (line in Coconut source)
        == "string: 'abcdefghi ...")  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens)  #410 (line in Coconut source)


def test_one_token() -> None:  #453 (line in Coconut source)
    assert T.cast(T.Any, v3.lexOneToken("  \n# a\nx", "t")).x[1] == "\nx"  #454 (line in Coconut source)
    assert v3.lexOneToken("x  y", "t").x == (  #455 (line in Coconut source)
        IdentifierToken(SpanPoint("t", 1, 1), "x"),  #456 (line in Coconut source)
        "  y")  #457 (line in Coconut source)
    assert v3.lexOneToken("  x", "t").x == (IndentToken(SpanPoint("t", 1, 3)), "x")  #459 (line in Coconut source)
    assert v3.lexOneToken("", "t").x == (EOFToken(SpanEmpty()), "")  #460 (line in Coconut source)
    assert v3.lexOneToken("?x", "t") == Left(UnexpectedChar("?", Sloc("t", 1, 1)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_one_token)  #453 (line in Coconut source)


def test_locations() -> None:  #464 (line in Coconut source)
    start = initialSrcLocation("t")  #465 (line in Coconut source)
    assert incTab(incColumn(2, start)) == Sloc("t", 1, 9)  #466 (line in Coconut source)
    assert incTab(Sloc("t", 1, 9)) == Sloc("t", 1, 17)  #467 (line in Coconut source)
    assert decColumn(5, start) == start  #468 (line in Coconut source)
    assert decColumn(2, Sloc("t", 1, 3)) == start  #469 (line in Coconut source)
    assert incLine(2, Sloc("t", 1, 3)) == Sloc("t", 3, 1)  #470 (line in Coconut source)
    assert mkSrcSpan(start, Sloc("t", 2, 1)) == SpanMultiLine("t", 1, 1, 2, 1)  #471 (line in Coconut source)
    assert mkSrcSpan(start, NoLocation()) == SpanEmpty()  #472 (line in Coconut source)
    assert spanStartPoint(SpanCoLinear("t", 1, 2, 3)) == SpanPoint("t", 1, 2)  #473 (line in Coconut source)
    assert combineSrcSpans(SpanEmpty(), SpanPoint("t", 1, 2)) == SpanPoint("t", 1, 2)  #474 (line in Coconut source)
    assert spanning(SpanPoint("t", 1, 2), [SpanPoint("t", 1, 4), SpanPoint("t", 2, 1)]) == (  #475 (line in Coconut source)
        SpanMultiLine("t", 1, 2, 2, 1))  #476 (line in Coconut source)
    assert getSpan((Just(SpanPoint("t", 1, 2)), nothing)) == SpanPoint("t", 1, 2)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locations)  #464 (line in Coconut source)


def test_escapes() -> None:  #481 (line in Coconut source)
    assert unescapeString(r"a\n\x41\101\'\"\\n\
b\q") == "a\nAA'\"\\nb\\q"  #483 (line in Coconut source)
    assert unescapeString(r"\x4g\7") == "\x04g\x07"  #484 (line in Coconut source)
    assert unescapeRawString(r"\n") == r"\n"  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_escapes)  #481 (line in Coconut source)
