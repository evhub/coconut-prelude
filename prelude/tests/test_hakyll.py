#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9775b552

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_hakyll.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Hakyll, mostly the hakyll package's own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import contextlib as _contextlib  #5 (line in Coconut source)
import datetime as _datetime  #6 (line in Coconut source)
import io as _io  #7 (line in Coconut source)
import os  #8 (line in Coconut source)
import pathlib  #9 (line in Coconut source)
import socket as _socket  #10 (line in Coconut source)
import threading as _threading  #11 (line in Coconut source)
import time as _time  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import urllib.request as _request  #14 (line in Coconut source)
from http.client import HTTPException as _HTTPException  #15 (line in Coconut source)

import pytest  #17 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  #19 (line in Coconut source)
from prelude import *  #19 (line in Coconut source)
_coconut_star_import_0.finish()  #19 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #20 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #20 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.io import unIO  #22 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Commonmark import addAttribute  #24 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #25 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #25 (line in Coconut source)
from prelude.Control.Exception import throw  #26 (line in Coconut source)
from prelude.Data.Aeson import decode  #27 (line in Coconut source)
from prelude.Data.Either import isLeft  #28 (line in Coconut source)
from prelude.Data.IORef import newIORef  #29 (line in Coconut source)
from prelude.Data.IORef import readIORef  #29 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #29 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #30 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #30 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Hakyll")  #31 (line in Coconut source)
from prelude.Hakyll import *  #31 (line in Coconut source)
_coconut_star_import_1.finish()  #31 (line in Coconut source)
from prelude.Hakyll import _coconut_op_U2e_U26_U26_U2e  #32 (line in Coconut source)
from prelude.Hakyll import _coconut_op_U2e_U7c_U7c_U2e  #32 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerDone  #33 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerError  #33 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerErrorMessages  #33 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilerRead  #33 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTry  #33 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import runCompiler  #33 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import outOfDate  #41 (line in Coconut source)
from prelude.Hakyll.Core.Provider import newProvider  #42 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceExists  #42 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceMetadata  #42 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Metadata import parsePage  #43 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import runRules  #44 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import run  #45 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunMode  #45 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunModeNormal  #45 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunModePrintOutOfDate  #45 (line in Coconut source)
from prelude.Hakyll.Core.Store import Found  #51 (line in Coconut source)
from prelude.Hakyll.Core.Store import get  #51 (line in Coconut source)
from prelude.Hakyll.Core.Store import isMember  #51 (line in Coconut source)
from prelude.Hakyll.Core.Store import NotFound  #51 (line in Coconut source)
from prelude.Hakyll.Core.Store import set_  #51 (line in Coconut source)
from prelude.Hakyll.Core.Store import WrongType  #51 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Call  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Chunk  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Expr  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import For  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Ident  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import If  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import parseTemplateElemsFile  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Partial  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import StringLiteral  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimL  #52 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimR  #52 (line in Coconut source)
from prelude.tests.helpers import raised  #65 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #66 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #66 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagOpen  #67 (line in Coconut source)
import prelude.Hakyll.Commands as Commands  #68 (line in Coconut source)
import prelude.Hakyll.Core.Logger as Logger  #69 (line in Coconut source)
import prelude.Hakyll.Core.Runtime as Runtime  #70 (line in Coconut source)
import prelude.Hakyll.Core.Store as Stores  #71 (line in Coconut source)


_FILES = {  #74 (line in Coconut source)
    "example.md": """\
---
title: An example
---

This is an example.
""",  #81 (line in Coconut source)
    "example.md.metadata": """\
external: External data
date: 2012-10-22 14:35:24
subblog: food
intfield: 42
numfield: 3.14
""",  #88 (line in Coconut source)
    "russian.md": """\
Статья 18

Каждый человек имеет право на свободу мысли, совести и религии; это
право включает свободу менять свою религию или убеждения и свободу
исповедовать свою религию или убеждения как единолично, так и сообща с
другими, публичным или частным порядком в учении, богослужении и
выполнении религиозных и ритуальных обрядов.

Статья 19

Каждый человек имеет право на свободу убеждений и на свободное выражение
их; это право включает свободу беспрепятственно придерживаться своих
убеждений и свободу искать, получать и распространять информацию и идеи
любыми средствами и независимо от государственных границ.
""",  #104 (line in Coconut source)
    "posts/2010-08-26-birthday.md": """\
It's my birthday today.
""",  #107 (line in Coconut source)
    "posts/2018-09-26.md": """\
Something happened today.
""",  #110 (line in Coconut source)
    "posts/2019/05/10/tomorrow.md": """\
This day hasn't happened yet (as of writing this).
""",  #113 (line in Coconut source)
    "template.html": """\
<div>
    I'm so rich I have $$3.

    $rev("foo")$
    $rev(rev("foo"))$

    $if(body)$
    I have body
    $else$
    or no
    $endif$

    $if(unbound)$
    should not be printed
    $endif$

    $if(body)$
    should be printed
    $endif$

    <ul>
    $for(authors)$
        <li>$name$</li>
    $endfor$
    </ul>

    $for(authors)$$name$$sep$, $endfor$

    $body$
</div>
""",  #145 (line in Coconut source)
    "template.html.out": """\
<div>
    I'm so rich I have $3.

    oof
    foo

    
    I have body
    

    

    
    should be printed
    

    <ul>
    
        <li>Jan</li>
    
        <li>Piet</li>
    
    </ul>

    Jan, Piet

    <p>This is an example.</p>
</div>
""",  #175 (line in Coconut source)
    "strip.html": """\
<div>
    I'm so rich I have $$3.

    $rev("foo")$
    $-rev(rev("foo"))$

    $if(body)-$
    I have body
    $else-$
    or no
    $-endif-$

    $if(unbound)$
    should not be printed
    $endif$

    $-if(body)-$
    should be printed
    $-endif$

    <ul>
    $for(authors)-$
        <li>$name$</li>
    $endfor-$
    </ul>

    $for(authors)-$
        $name-$
        $sep$,
    $-endfor$

    $body$
</div>

""",  #211 (line in Coconut source)
    "strip.html.out": """\
<div>
    I'm so rich I have $3.

    ooffoo

    I have body
    should be printed

    <ul>
    <li>Jan</li>
    <li>Piet</li>
    </ul>

    Jan,Piet

    <p>This is an example.</p>
</div>

""",  #231 (line in Coconut source)
    "just-meta.html": """\
<pre>
external: {$external$}
date: {$date$}
subblog: {$subblog$}
intfield: {$intfield$}
numfield: {$numfield$}
</pre>
""",  #240 (line in Coconut source)
    "just-meta.html.out": """\
<pre>
external: {External data}
date: {2012-10-22 14:35:24}
subblog: {food}
intfield: {42}
numfield: {3.14}
</pre>
""",  #249 (line in Coconut source)
    "partial.html": """\
<p>This is a file that includes a partial.</p>

$partial("partial-helper.html")$
""",  #254 (line in Coconut source)
    "partial.html.out": """\
<p>This is a file that includes a partial.</p>

<p>This is an included partial.</p>

This is an example.


""",  #263 (line in Coconut source)
    "partial-helper.html": """\
<p>This is an included partial.</p>

$body$
""",  #268 (line in Coconut source)
    "embed.html": """\
<p>$body$</p>
""",  #271 (line in Coconut source)
    "template-empty.html": """\
"""}  #273 (line in Coconut source)

_CSS = [  #276 (line in Coconut source)
    ("something something", " something  \n\t\r  something "),  #277 (line in Coconut source)
    ("abc \"  \t\n\r  \" xyz", "abc \"  \t\n\r  \" xyz"),  #278 (line in Coconut source)
    ("abc '  \t\n\r  ' xyz", "abc '  \t\n\r  ' xyz"),  #279 (line in Coconut source)
    ("before after", "before /* abc { } ;; \n\t\r */ after"), (  #280 (line in Coconut source)
        "before \"/* abc { } ;; \n\t\r */\" after",  #282 (line in Coconut source)
        "before \"/* abc { } ;; \n\t\r */\" after"),  #283 (line in Coconut source)
    ("}", ";   }"),  #285 (line in Coconut source)
    (";{};", " ;  {  }  ;  "),  #286 (line in Coconut source)
    ("text,", "text  ,  "),  #287 (line in Coconut source)
    ("a>b", "a > b"),  #288 (line in Coconut source)
    ("a+b", "a + b"),  #289 (line in Coconut source)
    ("a!b", "a ! b"), (  #290 (line in Coconut source)
        "calc(1px + 100%/(5 + 3) - (3px + 2px)*5)",  #292 (line in Coconut source)
        "calc( 1px + 100% / ( 5 +  3) - calc( 3px + 2px ) * 5 )"), (  #293 (line in Coconut source)
        "clamp(2.25rem, 2vw + 1.5rem, 3.25rem)",  #296 (line in Coconut source)
        "clamp(2.25rem,  2vw  +     1.5rem, 3.25rem)"),  #297 (line in Coconut source)
    ("max(1px, 2px + 3px)", "max( 1px,  2px  +  3px )"),  #299 (line in Coconut source)
    ("min(1px, 2px + 3px)", "min(1px, 2px + 3px)"),  #300 (line in Coconut source)
    ("round(up, 1px + 2px, 1px)", "round(up, 1px + 2px, 1px)"),  #301 (line in Coconut source)
    ("max(1px, (2px + 3px))", "max(1px, calc(2px + 3px))"),  #302 (line in Coconut source)
    ("minmax(1px,2fr)", "minmax(1px, 2fr)"),  #303 (line in Coconut source)
    ("-webkit-calc(1px + 2px)", "-webkit-calc(1px + 2px)"),  #304 (line in Coconut source)
    ("}", ";   }  "),  #305 (line in Coconut source)
    ("\"  { } ; , \"", "\"  { } ; , \""),  #306 (line in Coconut source)
    ("\" }\"", "\" }\""),  #307 (line in Coconut source)
    ("\"{ \"", "\"{ \""),  #308 (line in Coconut source)
    ("\"   '   \"", "\"   '   \""),  #309 (line in Coconut source)
    ("'   \"   '", "'   \"   '"),  #310 (line in Coconut source)
    ("abc '{ '", "abc '{ '"),  #311 (line in Coconut source)
    ("abc \"{ \"", "abc \"{ \""),  #312 (line in Coconut source)
    ("abc :xyz", "abc : xyz"),  #313 (line in Coconut source)
    (";", ";;;;;;;")]  #314 (line in Coconut source)

_CAPTURES = [  #317 (line in Coconut source)
    (Just(["bar",]), "foo/**", "foo/bar"),  #318 (line in Coconut source)
    (Just(["foo/bar",]), "**", "foo/bar"),  #319 (line in Coconut source)
    (nothing, "*", "foo/bar"),  #320 (line in Coconut source)
    (Just([]), "foo", "foo"),  #321 (line in Coconut source)
    (Just(["foo",]), "*/bar", "foo/bar"),  #322 (line in Coconut source)
    (Just(["foo/bar",]), "**/qux", "foo/bar/qux"),  #323 (line in Coconut source)
    (Just(["foo/bar", "qux"]), "**/*", "foo/bar/qux"),  #324 (line in Coconut source)
    (Just(["foo", "bar/qux"]), "*/**", "foo/bar/qux"),  #325 (line in Coconut source)
    (Just(["foo",]), "*.html", "foo.html"),  #326 (line in Coconut source)
    (nothing, "*.html", "foo/bar.html"),  #327 (line in Coconut source)
    (Just(["foo/bar",]), "**.html", "foo/bar.html"),  #328 (line in Coconut source)
    (Just(["foo/bar", "wut"]), "**/qux/*", "foo/bar/qux/wut"),  #329 (line in Coconut source)
    (Just(["lol", "fun/large"]), "*cat/**.jpg", "lolcat/fun/large.jpg"),  #330 (line in Coconut source)
    (nothing, "\\*.jpg", "foo.jpg"), (  #331 (line in Coconut source)
        Just(["xyz", "42"]),  #333 (line in Coconut source)
        fromRegex("cat-([a-z]+)/foo([0-9]+).jpg"),  #334 (line in Coconut source)
        "cat-xyz/foo42.jpg")]  #335 (line in Coconut source)


@pytest.fixture(autouse=True)  #340 (line in Coconut source)
def _in_a_directory(tmp_path: pathlib.Path, monkeypatch: T.Any) -> None:  #341 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #342 (line in Coconut source)
    consume(starmap(_write_file, _FILES.items()))  #343 (line in Coconut source)
    _write_file("images/favicon.ico", "not really an icon")  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_a_directory)  #340 (line in Coconut source)


def _write_file(name: str, text: str) -> None:  #347 (line in Coconut source)
    path = pathlib.Path("data", name)  #348 (line in Coconut source)
    path.parent.mkdir(parents=True, exist_ok=True)  #349 (line in Coconut source)
    path.write_text(text, encoding="utf-8")  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #347 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _site(name: str) -> str:  #353 (line in Coconut source)
    return _coconut_tail_call_of(pathlib.Path("_testsite", name).read_text)(encoding="utf-8")  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_site)  #353 (line in Coconut source)


_CONFIG = defaultConfiguration._replace(  #356 (line in Coconut source)
    destinationDirectory="_testsite",  #357 (line in Coconut source)
    storeDirectory="_teststore",  #358 (line in Coconut source)
    tmpDirectory="_testtmp",  #359 (line in Coconut source)
    providerDirectory="data")  #360 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _new_store() -> T.Any:  #364 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Stores.new(True, "_teststore"))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_store)  #364 (line in Coconut source)


def _provider() -> T.Any:  #367 (line in Coconut source)
    return unIO(newProvider(_new_store(), lambda _: pure(False), "data"))[0]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_provider)  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _compile(  #370 (line in Coconut source)
    name: str,  #371 (line in Coconut source)
    compiler: Compiler[T.Any]  #372 (line in Coconut source)
    ) -> T.Any:  #373 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runCompiler(compiler, CompilerRead(  #373 (line in Coconut source)
        _CONFIG, fromFilePath(name), _provider(), frozenset(), mempty, _new_store(),  #374 (line in Coconut source)
        unIO(Logger.new(Logger.Error())))))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compile)  #370 (line in Coconut source)


def _done(name: str, compiler: Compiler[T.Any]) -> T.Any:  #379 (line in Coconut source)
    result = _compile(name, compiler)  #380 (line in Coconut source)
    assert (isinstance)(result, CompilerDone), result  #381 (line in Coconut source)
    return result.value  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #379 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _errors(name: str, compiler: Compiler[T.Any]) -> _coconut.typing.Sequence[str]:  #385 (line in Coconut source)
    result = _compile(name, compiler)  #386 (line in Coconut source)
    assert (isinstance)(result, CompilerError)  #387 (line in Coconut source)
    return _coconut_tail_call_of(compilerErrorMessages)(result.errors)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_errors)  #385 (line in Coconut source)


def _run(  #391 (line in Coconut source)
    rules: Rules[T.Any],  #392 (line in Coconut source)
    mode: RunMode=RunModeNormal()) -> (  #393 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.List[(_coconut.typing.Tuple[T.Any, str])]]):  #394 (line in Coconut source)
    logger, messages = unIO(Logger.newInMem)  #395 (line in Coconut source)
    code, _ = unIO(run(mode, _CONFIG, logger, rules))  #396 (line in Coconut source)
    return code, unIO(messages)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #391 (line in Coconut source)


def _failures(messages: T.List[(_coconut.typing.Tuple[T.Any, str])]) -> T.List[str]:  #400 (line in Coconut source)
    return [text for level, text in messages if level == Logger.Error()]  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failures)  #400 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def _made(messages: T.List[(_coconut.typing.Tuple[T.Any, str])]) -> T.List[str]:  #405 (line in Coconut source)
    return _coconut_tail_call_of(sorted)(  #405 (line in Coconut source)
        (text.split()[-1]  #406 (line in Coconut source)
        for _, text in messages  #407 (line in Coconut source)
        if text.startswith(("  updated ", "  cached "))))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _paragraphs(item: Item[str]) -> Compiler[Item[str]]:  #412 (line in Coconut source)
    return _coconut_tail_call_of(withItemBody)(  #412 (line in Coconut source)
        lambda text: pure("\n".join((f"<p>{line}</p>" for line in text.splitlines()))), item)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraphs)  #412 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _version(name: str, path: str) -> Identifier:  #417 (line in Coconut source)
    return _coconut_tail_call_of(setVersion)(  #417 (line in Coconut source)
        Just(name), fromFilePath(path))  #418 (line in Coconut source)


# Identifiers and patterns


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version)  #417 (line in Coconut source)


@pytest.mark.parametrize("expected, pattern, path", _CAPTURES)  #425 (line in Coconut source)
def test_capture(expected: T.Any, pattern: T.Any, path: str) -> None:  #426 (line in Coconut source)
    assert capture(pattern, path) == expected  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_capture)  #425 (line in Coconut source)


def test_matches() -> None:  #430 (line in Coconut source)
    foo = fromFilePath("foo")  #431 (line in Coconut source)
    assert matches(fromList(["foo.markdown",]), "foo.markdown")  #432 (line in Coconut source)
    assert not matches(fromList(["foo",]), setVersion(Just("x"), foo))  #433 (line in Coconut source)
    assert matches(fromVersion(Just("xz")), _version("xz", "bar"))  #434 (line in Coconut source)
    assert matches(fromRegex("^foo/[^x]*$"), "foo/bar")  #435 (line in Coconut source)
    assert not matches(fromRegex("^foo/[^x]*$"), "foo/barx")  #436 (line in Coconut source)
    assert matches(complement("foo.markdown"), "bar.markdown")  #437 (line in Coconut source)
    assert not matches(complement("foo.markdown"), "foo.markdown")  #438 (line in Coconut source)
    assert matches((_coconut_op_U2e_U7c_U7c_U2e)(fromGlob("foo"), fromGlob("bar")), "bar")  #439 (line in Coconut source)
    assert not matches((_coconut_op_U2e_U26_U26_U2e)(fromGlob("bar"), hasNoVersion), _version("xz", "bar"))  #440 (line in Coconut source)
    assert matches(fromGlob("*.md") & ~fromGlob("draft*"), "post.md")  #441 (line in Coconut source)
    assert not matches(fromGlob("*.md") & ~fromGlob("draft*"), "draft.md")  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matches)  #430 (line in Coconut source)


def test_identifiers() -> None:  #445 (line in Coconut source)
    assert toFilePath(fromFilePath("foo/bar.md")) == "foo/bar.md"  #446 (line in Coconut source)
    assert show(_version("raw", "foo")) == "foo (raw)"  #447 (line in Coconut source)
    assert sorted([_version("a", "a"), fromFilePath("b")]) == [  #448 (line in Coconut source)
        fromFilePath("b"), _version("a", "a")]  #449 (line in Coconut source)


# Dependencies

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_identifiers)  #445 (line in Coconut source)


_POSTS = frozenset(map(fromFilePath, ["posts/01.md", "posts/02.md"]))  #455 (line in Coconut source)
_FACTS: T.Any = {  #456 (line in Coconut source)
    fromFilePath("posts/01.md"): (),  #457 (line in Coconut source)
    fromFilePath("posts/02.md"): (),  #458 (line in Coconut source)
    fromFilePath("index.md"): (  #459 (line in Coconut source)
        contentDependency(PatternDependency(fromGlob("posts/*"), _POSTS)),  #460 (line in Coconut source)
        contentDependency(IdentifierDependency(fromFilePath("posts/01.md"))),  #461 (line in Coconut source)
        contentDependency(IdentifierDependency(fromFilePath("posts/02.md")))),  #462 (line in Coconut source)
    fromFilePath("sidebar"): (  #464 (line in Coconut source)
        metadataDependency(PatternDependency(fromGlob("posts/*"), _POSTS)),)}  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #456 (line in Coconut source)


@pytest.mark.parametrize("more, less, content, metadata, expected", [  #470 (line in Coconut source)
    ([], [], ["posts/02.md",], [], ["index.md", "posts/02.md"]),  #471 (line in Coconut source)
    (["about.md",], [], [], [], ["about.md",]),  #472 (line in Coconut source)
    ([], ["posts/01.md",], [], [], ["index.md", "sidebar"]),  #473 (line in Coconut source)
    ([], [], [], ["posts/01.md",], ["sidebar",]),  #474 (line in Coconut source)
    ([], [], ["posts/01.md",], [], ["index.md", "posts/01.md"])])  #475 (line in Coconut source)
def test_out_of_date(  #477 (line in Coconut source)
    more: _coconut.typing.Sequence[str],  #478 (line in Coconut source)
    less: _coconut.typing.Sequence[str],  #479 (line in Coconut source)
    content: _coconut.typing.Sequence[str],  #480 (line in Coconut source)
    metadata: _coconut.typing.Sequence[str],  #481 (line in Coconut source)
    expected: _coconut.typing.Sequence[str]  #482 (line in Coconut source)
    ) -> None:  #483 (line in Coconut source)
    names = [name for name in _FACTS if toFilePath(name) not in less]  #484 (line in Coconut source)
    old, _, _ = outOfDate(  #485 (line in Coconut source)
        [*map(fromFilePath, more), *names],  #486 (line in Coconut source)
        frozenset(map(fromFilePath, content)),  #487 (line in Coconut source)
        frozenset(map(fromFilePath, metadata)),  #488 (line in Coconut source)
        _FACTS)  #489 (line in Coconut source)
    assert sorted(map(toFilePath, old)) == expected  #491 (line in Coconut source)


# Files, metadata, and what's kept


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_out_of_date)  #470 (line in Coconut source)


def test_provider() -> None:  #497 (line in Coconut source)
    provider = _provider()  #498 (line in Coconut source)
    assert resourceExists(provider, fromFilePath("example.md"))  #499 (line in Coconut source)
    metadata = unIO(resourceMetadata(provider, fromFilePath("example.md")))  #500 (line in Coconut source)
    assert lookupString("title", metadata) == Just("An example")  #501 (line in Coconut source)
    assert lookupString("external", metadata) == Just("External data")  #502 (line in Coconut source)
    assert unIO(resourceMetadata(provider, fromFilePath("doesntexist.md"))) == {}  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_provider)  #497 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def _parsed_page(text: str) -> (_coconut.typing.Tuple[Metadata, str]):  #506 (line in Coconut source)
    return _coconut_tail_call_of((either))(throw, ident, parsePage(text))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_page)  #506 (line in Coconut source)


def test_parse_page() -> None:  #509 (line in Coconut source)
    metadata, body = _parsed_page("---\nfoo: bar\n---\nqux\n")  #510 (line in Coconut source)
    assert (lookupString("foo", metadata), body) == (Just("bar"), "qux\n")  #511 (line in Coconut source)
    long_metadata, long_body = _parsed_page(  #512 (line in Coconut source)
        "---\ndescription: A long description that would look better if it\n"  #513 (line in Coconut source)
        + "             spanned multiple lines and was indented\n---\nHello I am dog\n")  #514 (line in Coconut source)
    assert long_body == "Hello I am dog\n", TYPE_CHECKING or _coconut_assert_msg('long_body == "Hello I am dog\\n"', 'long_body', long_body)  #516 (line in Coconut source)
    assert lookupString("description", long_metadata) == Just(  #517 (line in Coconut source)
        "A long description that would look better if it spanned multiple lines and was indented")  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_page)  #509 (line in Coconut source)


@pytest.mark.parametrize("expected, routes, name", [  #522 (line in Coconut source)
    ("foo.html", setExtension("html"), "foo"),  #523 (line in Coconut source)
    ("foo.html", setExtension(".html"), "foo"),  #524 (line in Coconut source)
    ("foo.html", setExtension("html"), "foo.markdown"),  #525 (line in Coconut source)
    ("foo.html", setExtension(".html"), "foo.markdown"),  #526 (line in Coconut source)
    ("neve ro ddo reven", customRoute(_coconut_base_compose(toFilePath, ((_coconut.operator.itemgetter((_coconut.slice(None, None, -1)))), 0, False))), "never odd or even"),  #527 (line in Coconut source)
    ("foo", constRoute("foo"), "bar"),  #528 (line in Coconut source)
    ("tags/bar.xml", gsubRoute("rss/", lambda _: ""), "tags/rss/bar.xml"), (  #529 (line in Coconut source)
        "tags/bar.xml",  #531 (line in Coconut source)
        (composeRoutes)(gsubRoute("rss/", lambda _: ""), setExtension("xml")),  #532 (line in Coconut source)
        "tags/rss/bar"), (  #533 (line in Coconut source)
        "food/example.md",  #536 (line in Coconut source)
        metadataRoute(lambda metadata: customRoute(  #537 (line in Coconut source)
            lambda name: fromMaybe("", lookupString("subblog", metadata)) + "/" + toFilePath(  #538 (line in Coconut source)
                name))),  #539 (line in Coconut source)
        "example.md")])  #542 (line in Coconut source)
def test_routes(expected: str, routes: T.Any, name: str) -> None:  #545 (line in Coconut source)
    assert unIO(runRoutes(routes, _provider(), fromFilePath(name)))[0] == Just(expected)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes)  #522 (line in Coconut source)


def test_store() -> None:  #549 (line in Coconut source)
    store = _new_store()  #550 (line in Coconut source)
    unIO(set_(store, ["foo", "bar"], "qux"))  #551 (line in Coconut source)
    assert unIO(get(store, ["foo", "bar"])) == Found("qux")  #552 (line in Coconut source)
    assert unIO(get(_new_store(), ["foo", "bar"], str)) == Found("qux")  #553 (line in Coconut source)
    assert unIO(get(store, ["foo", "baz"])) == NotFound()  #554 (line in Coconut source)
    assert unIO(get(store, ["foo", "bar"], int)) == WrongType(int, str)  #555 (line in Coconut source)
    assert unIO(isMember(store, ["foo", "bar"]))  #556 (line in Coconut source)
    assert not unIO(isMember(store, ["foo", "baz"]))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_store)  #549 (line in Coconut source)


def test_unix_filter() -> None:  #560 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    def _coconut_lambda_0(program: str, *args: str):  #561 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(getResourceString, _coconut_partial(withItemBody, _coconut_partial(unixFilter, program, list(args))))  #562 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #561 (line in Coconut source)



    filtered = _coconut_lambda_0  #561 (line in Coconut source)
    text = _done("russian.md", getResourceString).itemBody  #564 (line in Coconut source)
    reversed_text = _done("russian.md", filtered("rev")).itemBody  #565 (line in Coconut source)
    assert reversed_text.splitlines() == [line[::-1] for line in text.splitlines()]  #566 (line in Coconut source)
    assert any(  #567 (line in Coconut source)
        ("exit code" in message for message in _errors("russian.md", filtered("false"))))  #568 (line in Coconut source)
    assert _errors("russian.md", filtered("head", "-#"))  #570 (line in Coconut source)


# Strings, HTML, and CSS


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unix_filter)  #560 (line in Coconut source)


def test_strings() -> None:  #576 (line in Coconut source)
    assert trim(" foo\n\t ") == "foo"  #577 (line in Coconut source)
    to_foo = lambda _: "foo"  #578 (line in Coconut source)
    assert [replaceAll(pattern, to_foo, text) for pattern, text in [  #579 (line in Coconut source)
        ("begin", "begin-end"),  #580 (line in Coconut source)
        ("end", "begin-end"),  #581 (line in Coconut source)
        ("abc", "no match"),  #582 (line in Coconut source)
        (".*", "full match"),  #583 (line in Coconut source)
        ("", "empty pattern"), ("empty input", "")  #584 (line in Coconut source)
        ]] == ["foo-end", "begin-foo", "no match", "foo", "empty pattern", ""]  #585 (line in Coconut source)
    assert (  #586 (line in Coconut source)
        replaceAll("0x[0-9]+", lambda found: str(int(found, 16)), "0x20 & 0x83") == "32 & 131")  #587 (line in Coconut source)
    assert [splitAll(pattern, text) for pattern, text in [  #589 (line in Coconut source)
        (",", "a,,b,,,c,,"),  #590 (line in Coconut source)
        ("[0-9]+", "abc123def456"),  #591 (line in Coconut source)
        (",", "no match"),  #592 (line in Coconut source)
        (".*", "full match"),  #593 (line in Coconut source)
        ("", "empty pattern"), ("empty input", ""), (", *", "λ, ∀x.x,  hi")  #594 (line in Coconut source)
        ]] == [  #595 (line in Coconut source)
        ["a", "b", "c"], ["abc", "def"], ["no match",], [], ["empty pattern",],  #596 (line in Coconut source)
        [], ["λ", "∀x.x", "hi"]]  #597 (line in Coconut source)
    assert [needlePrefix(needle, text) for needle, text in [  #599 (line in Coconut source)
        ("cd", "abcde"),  #600 (line in Coconut source)
        ("ab", "xxab"),  #601 (line in Coconut source)
        ("a", "xx"),  #602 (line in Coconut source)
        ("ab", "xabxab"),  #603 (line in Coconut source)
        ("ab", "abc"),  #604 (line in Coconut source)
        ("ab", "abab"),  #605 (line in Coconut source)
        ("", "")  #606 (line in Coconut source)
        ]] == [Just("ab"), Just("xx"), nothing, Just("x"), Just(""), Just(""), nothing]  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #576 (line in Coconut source)


@pytest.mark.parametrize("expected, css", _CSS)  #610 (line in Coconut source)
def test_compress_css(expected: str, css: str) -> None:  #611 (line in Coconut source)
    assert compressCss(css) == expected  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compress_css)  #610 (line in Coconut source)


def test_html() -> None:  #615 (line in Coconut source)
    assert demoteHeaders("<h1>A h1 title</h1>") == "<h2>A h1 title</h2>"  #616 (line in Coconut source)
    assert demoteHeaders("<h6>A h6 title</h6>") == "<h6>A h6 title</h6>"  #617 (line in Coconut source)
    assert demoteHeadersBy(2, "<h1>A h1 title</h1>") == "<h3>A h1 title</h3>"  #618 (line in Coconut source)
    assert demoteHeadersBy(2, "<h5>A h5 title</h5>") == "<h6>A h5 title</h6>"  #619 (line in Coconut source)
    assert demoteHeadersBy(0, "<h4>A h4 title</h4>") == "<h4>A h4 title</h4>"  #620 (line in Coconut source)
    assert getUrls([  #621 (line in Coconut source)
        TagOpen("img", [("src", "/image1.png"),]),  #622 (line in Coconut source)
        TagOpen("a", [("href", "https://example.com"),]),  #623 (line in Coconut source)
        TagOpen("object", [("data", "/game.swf"),]),  #624 (line in Coconut source)
        TagOpen("video", [("poster", "/poster.jpeg"),])  #625 (line in Coconut source)
        ]) == ["/image1.png", "https://example.com", "/game.swf", "/poster.jpeg"]  #626 (line in Coconut source)
    assert getUrls([  #627 (line in Coconut source)
        TagOpen("img", [("srcset", "/image1.png 10w, /image2.jpeg, /image3.bmp 1.3x"),]),  #628 (line in Coconut source)
        ]) == ["/image1.png", "/image2.jpeg", "/image3.bmp"]  #629 (line in Coconut source)
    assert getUrls([  #630 (line in Coconut source)
        TagOpen(  #631 (line in Coconut source)
            "img", [("srcset", "/image1.png 10wide, /image2.jpeg, /image3.bmp 1.3px"),]),  #632 (line in Coconut source)
        ]) == []  #634 (line in Coconut source)
    assert stripTags("<p>foo</p>") == "foo" == stripTags("<p>foo</p")  #635 (line in Coconut source)
    assert stripTags("<p>foo</p> bar") == "foo bar"  #636 (line in Coconut source)
    assert escapeHtml("Me & Dean") == "Me &amp; Dean"  #637 (line in Coconut source)
    assert escapeHtml("<img>") == "&lt;img&gt;"  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_html)  #615 (line in Coconut source)


@pytest.mark.parametrize("func, html, expected", [  #641 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), '<a href="foo">bar</a>', '<a href="FOO">bar</a>'),  #642 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), '<img src="oh bar" />', '<img src="OH BAR" />'), (  #643 (line in Coconut source)
        lambda _: "foo",  #645 (line in Coconut source)
        '<img srcset="/path/to/image.png 200w" />',  #646 (line in Coconut source)
        '<img srcset="foo 200w" />'),  #647 (line in Coconut source)
        (lambda _: "bar",  #650 (line in Coconut source)
        '<img srcset="/small.jpeg 200w, /img/large.jpeg 400w" />',  #651 (line in Coconut source)
        '<img srcset="bar 200w, bar 400w" />')])  #652 (line in Coconut source)
def test_with_urls(func: _coconut.typing.Callable[[str], str], html: str, expected: str) -> None:  #655 (line in Coconut source)
    assert withUrls(func, html) == expected  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_urls)  #641 (line in Coconut source)


@pytest.mark.parametrize("html", [  #659 (line in Coconut source)
    '<script>"sup"</script>',  #660 (line in Coconut source)
    "<code>&lt;stdio&gt;</code>",  #661 (line in Coconut source)
    "<style>body > p { line-height: 1.3 }</style>",  #662 (line in Coconut source)
    '<meta bar="foo" />',  #663 (line in Coconut source)
    '<img srcset="/image1.png 200px" />',  #664 (line in Coconut source)
    "a &amp b &copy; <!-- c > d --> <br />"])  #665 (line in Coconut source)
def test_with_urls_changes_nothing_else(html: str) -> None:  #667 (line in Coconut source)
    assert withUrls(ident, html) == html  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_urls_changes_nothing_else)  #659 (line in Coconut source)


def test_urls() -> None:  #671 (line in Coconut source)
    assert [*map(toUrl, [  #672 (line in Coconut source)
        "foo/bar.html",  #673 (line in Coconut source)
        "foo\\bar.html",  #674 (line in Coconut source)
        "/",  #675 (line in Coconut source)
        "/funny-pics.html",  #676 (line in Coconut source)
        "funny pics.html",  #677 (line in Coconut source)
        "/!*'();:@&.html",  #678 (line in Coconut source)
        "=+$,/?#[].html", "\u3042\U0001d407\u2200"]),] == [  #679 (line in Coconut source)
        "/foo/bar.html", "/foo/bar.html", "/", "/funny-pics.html", "/funny%20pics.html",  #681 (line in Coconut source)
        "/%21%2A%27%28%29%3B%3A%40%26.html", "/%3D%2B%24%2C/%3F%23%5B%5D.html",  #682 (line in Coconut source)
        "/%E3%81%82%F0%9D%90%87%E2%88%80"]  #683 (line in Coconut source)
    assert [*map(toSiteRoot, [  #685 (line in Coconut source)
        "/foo/bar.html",  #686 (line in Coconut source)
        "index.html",  #687 (line in Coconut source)
        "/index.html",  #688 (line in Coconut source)
        "foo/bar/qux",  #689 (line in Coconut source)
        "./foo/bar.html",  #690 (line in Coconut source)
        "/foo/./bar.html"]),] == [  #691 (line in Coconut source)
        "..", ".", ".", "../..", "..", ".."]  #692 (line in Coconut source)
    assert [*map(isExternal, [  #693 (line in Coconut source)
        "http://reddit.com",  #694 (line in Coconut source)
        "https://mail.google.com",  #695 (line in Coconut source)
        "//ajax.googleapis.com",  #696 (line in Coconut source)
        "../header.png",  #697 (line in Coconut source)
        "/foo/index.html"]),] == [  #698 (line in Coconut source)
        True, True, True, False, False]  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urls)  #671 (line in Coconut source)


@pytest.mark.parametrize("root, html, expected", [  #702 (line in Coconut source)
    ("..", '<a href="/foo">bar</a>', '<a href="../foo">bar</a>'),  #703 (line in Coconut source)
    ("../..", '<img src="/a.png" />', '<img src="../../a.png" />'),  #704 (line in Coconut source)
    ("../..", '<video poster="/a.png"></video>', '<video poster="../../a.png"></video>'), (  #705 (line in Coconut source)
        "../..",  #707 (line in Coconut source)
        '<a href="http://haskell.org">H</a>',  #708 (line in Coconut source)
        '<a href="http://haskell.org">H</a>'), (  #709 (line in Coconut source)
        "../..",  #712 (line in Coconut source)
        '<script src="//a.com/b.js"></script>',  #713 (line in Coconut source)
        '<script src="//a.com/b.js"></script>'), (  #714 (line in Coconut source)
        ".",  #717 (line in Coconut source)
        '<img srcset="/a.png 200w, /b.png 400w" />',  #718 (line in Coconut source)
        '<img srcset="./a.png 200w, ./b.png 400w" />')])  #719 (line in Coconut source)
def test_relativize_urls(root: str, html: str, expected: str) -> None:  #722 (line in Coconut source)
    assert relativizeUrlsWith(root, html) == expected  #723 (line in Coconut source)


# Templates


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relativize_urls)  #702 (line in Coconut source)


@pytest.mark.parametrize("name", ["template.html", "strip.html", "just-meta.html"])  #729 (line in Coconut source)
def test_templates(name: str) -> None:  #730 (line in Coconut source)
    two = Compiler.__pure__([Item(fromFilePath("x"), who) for who in ("Jan", "Piet")])  #731 (line in Coconut source)
    context = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #732 (line in Coconut source)
        defaultContext,  #733 (line in Coconut source)
        listField("authors", bodyField("name"), two)),  #734 (line in Coconut source)
        functionField("rev", lambda args, _: pure(" ".join((arg[::-1] for arg in args))))))  #735 (line in Coconut source)
    filled = _done("example.md", ((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e_U3d)(  #737 (line in Coconut source)
        getResourceBody,  #738 (line in Coconut source)
        _paragraphs),  #739 (line in Coconut source)
        _coconut_partial(applyTemplate, _done(name, templateBodyCompiler).itemBody, context))))  #740 (line in Coconut source)
    assert filled.itemBody == _FILES[name + ".out"]  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_templates)  #729 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #745 (line in Coconut source)
    ("Hello $guest()$", [Chunk("Hello "), Expr(Call("guest", []))]), (  #746 (line in Coconut source)
        '$if(a("bar"))$foo$endif$',  #748 (line in Coconut source)
        [If(Call("a", [StringLiteral("bar"),]), [Chunk("foo"),], nothing),]), (  #749 (line in Coconut source)
        "$-if(body)-$\n$body$\n$-else-$\n$body$\n$-endif-$", [  #752 (line in Coconut source)
            TrimL(),  #754 (line in Coconut source)
            If(  #755 (line in Coconut source)
                Ident("body"),  #756 (line in Coconut source)
                [TrimR(), Chunk("\n"), Expr(Ident("body")), Chunk("\n"), TrimL()],  #757 (line in Coconut source)
                Just([TrimR(), Chunk("\n"), Expr(Ident("body")), Chunk("\n"), TrimL()])),  #758 (line in Coconut source)
            TrimR()]), (  #760 (line in Coconut source)
        "$-for(authors)-$\n   body   \n$-endfor-$", [  #764 (line in Coconut source)
            TrimL(),  #766 (line in Coconut source)
            For(Ident("authors"), [TrimR(), Chunk("\n   body   \n"), TrimL()], nothing),  #767 (line in Coconut source)
            TrimR()]),  #768 (line in Coconut source)
    ('$-partial("path")-$', [TrimL(), Partial(StringLiteral("path")), TrimR()]),  #771 (line in Coconut source)
    ("$-foo-$", [TrimL(), Expr(Ident("foo")), TrimR()])])  #772 (line in Coconut source)
def test_parse_template(text: str, expected: T.Any) -> None:  #774 (line in Coconut source)
    assert parseTemplateElemsFile("", text) == Right(expected)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_template)  #745 (line in Coconut source)


def test_parse_template_errors() -> None:  #778 (line in Coconut source)
    assert isLeft(parseTemplateElemsFile("", "a$b"))  #779 (line in Coconut source)
    assert isLeft(parseTemplateElemsFile("", "$for(xs)$\n  <p>foo</p>\n$endif$"))  #780 (line in Coconut source)
    assert (isinstance)(raised(lambda: readTemplate("$if(a)$")), ValueError)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_template_errors)  #778 (line in Coconut source)


def test_template_lists() -> None:  #784 (line in Coconut source)
    items = [Item(fromFilePath("item1"), "Hello"), Item(fromFilePath("item2"), "World")]  #785 (line in Coconut source)
    assert _done("item3", applyJoinTemplateList(  #786 (line in Coconut source)
        ", ", readTemplate("<b>$body$</b>"), defaultContext, items  #787 (line in Coconut source)
        )) == "<b>Hello</b>, <b>World</b>"  #788 (line in Coconut source)
    assert _done(  #789 (line in Coconut source)
        "item3",  #790 (line in Coconut source)
        applyTemplate(embedTemplate("data/embed.html"), defaultContext, items[0])  #791 (line in Coconut source)
        ).itemBody == "<p>Hello</p>\n"  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_template_lists)  #784 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def _filled(  #795 (line in Coconut source)
    text: str,  #796 (line in Coconut source)
    context: Context[str]=defaultContext  #797 (line in Coconut source)
    ) -> Compiler[str]:  #798 (line in Coconut source)
    return _coconut_tail_call_of(applyTemplate(  #798 (line in Coconut source)
        readTemplate(text), context, Item(fromFilePath("example.md"), "body")  #799 (line in Coconut source)
        ).__fmap__)(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #795 (line in Coconut source)


def test_template_errors() -> None:  #803 (line in Coconut source)
    message = _errors("example.md", _filled("$nope$"))[0]  #804 (line in Coconut source)
    assert message.startswith(  #805 (line in Coconut source)
        "Hakyll.Web.Template.applyTemplate: Failed to apply template {literal} to item example.md:\n"  #806 (line in Coconut source)
        + "In expr '$nope$',\n")  #807 (line in Coconut source)
    assert message.endswith("Missing field 'nope' in context")  #809 (line in Coconut source)
    assert (  #810 (line in Coconut source)
        "expected list but got string"  #811 (line in Coconut source)
        in _errors("example.md", _filled("$for(title)$$endfor$"))[0])  #812 (line in Coconut source)
    truth = (_coconut_op_U3c_U3e)(boolField("yes", lambda _: True), boolField("no", lambda _: False))  #814 (line in Coconut source)
    assert _done("a", _filled("$if(yes)$1$endif$$if(no)$2$else$3$endif$", truth)) == "13"  #815 (line in Coconut source)
    assert "expected string but got boolean" in _errors("a", _filled("$yes$", truth))[0]  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_template_errors)  #803 (line in Coconut source)


@pytest.mark.parametrize("name, expected", [  #819 (line in Coconut source)
    ("example.md", "October 22, 2012"),  #820 (line in Coconut source)
    ("posts/2010-08-26-birthday.md", "August 26, 2010"),  #821 (line in Coconut source)
    ("posts/2018-09-26.md", "September 26, 2018"),  #822 (line in Coconut source)
    ("posts/2019/05/10/tomorrow.md", "May 10, 2019")])  #823 (line in Coconut source)
def test_date_field(name: str, expected: str) -> None:  #825 (line in Coconut source)
    assert _done(name, getResourceBody.__bind__(  #826 (line in Coconut source)
        lambda item: dateField("date", "%B %e, %Y").unContext("date", [], item)  #827 (line in Coconut source)
        )) == StringField(expected)  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_date_field)  #819 (line in Coconut source)


def test_context_functions() -> None:  #831 (line in Coconut source)
    context = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #832 (line in Coconut source)
        mapContext(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), constField("a", "x")),  #833 (line in Coconut source)
        snippetField),  #834 (line in Coconut source)
        teaserField("t", "s")))  #835 (line in Coconut source)
    assert _done("a", _filled("$a$", context)) == "X"  #837 (line in Coconut source)
    assert "No argument to function" in _errors("a", _filled("$snippet()$", context))[0]  #838 (line in Coconut source)
    loud = mapContextBy((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ())), ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), (_coconut_op_U3c_U3e)(constField("a", "x"), constField("b", "y")))  #839 (line in Coconut source)
    assert _done("a", _filled("$a$$b$", loud)) == "Xy"  #840 (line in Coconut source)
    assert "can't map over a boolField" in _errors(  #841 (line in Coconut source)
        "a", _filled("$b$", mapContext(ident, boolField("b", lambda _: True)))  #842 (line in Coconut source)
        )[0]  #843 (line in Coconut source)
    assert _done("example.md", _filled('$modified$', modificationTimeField("modified", "%Y"))) == str(  #844 (line in Coconut source)
        _datetime.datetime.now(_datetime.timezone.utc).year)  #845 (line in Coconut source)


# Tags, feeds, and metadata for others


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_context_functions)  #831 (line in Coconut source)


def test_categories() -> None:  #852 (line in Coconut source)
    assert [*map(getCategory, [  #853 (line in Coconut source)
        "example.md", "posts/2010-08-26-birthday.md", "posts/2019/05/10/tomorrow.md"]),  #854 (line in Coconut source)
        ] == [["",], ["posts",], ["10",]]  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_categories)  #852 (line in Coconut source)


_FEED = FeedConfiguration("test", "test", "test", "", "example.org")  #858 (line in Coconut source)


@_coconut_tco  #861 (line in Coconut source)
def _feed(render: T.Any, title: str) -> Compiler[Item[str]]:  #861 (line in Coconut source)
    return _coconut_tail_call_of(render)(  #861 (line in Coconut source)
        _FEED, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #862 (line in Coconut source)
        constField("title", title), constField("description", "")), defaultContext),  #863 (line in Coconut source)
        [Item(fromFilePath("example.md"), "text"),])  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #861 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def _with_url(  #868 (line in Coconut source)
    compiler: Compiler[T.Any]  #869 (line in Coconut source)
    ) -> T.Any:  #870 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runCompiler(compiler, CompilerRead(  #870 (line in Coconut source)
        _CONFIG, fromFilePath("feed.xml"), _provider(), frozenset(), idRoute, _new_store(),  #871 (line in Coconut source)
        unIO(Logger.new(Logger.Error())))))  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_url)  #868 (line in Coconut source)


def test_feeds() -> None:  #876 (line in Coconut source)
    bad = _with_url(_feed(renderRss, "invalid & not xml"))  #877 (line in Coconut source)
    assert (isinstance)(bad, CompilerError)  #878 (line in Coconut source)
    assert "Generated feed contains invalid XML" in compilerErrorMessages(bad.errors)[0]  #879 (line in Coconut source)
    rss = _with_url(_feed(renderRss, "valid xml")).value.itemBody  #880 (line in Coconut source)
    assert "<pubDate>Mon, 22 Oct 2012 14:35:24 UT</pubDate>" in rss, TYPE_CHECKING or _coconut_assert_msg('"<pubDate>Mon, 22 Oct 2012 14:35:24 UT</pubDate>" in rss', 'rss', rss)  #881 (line in Coconut source)
    assert "<guid>example.org/example.md</guid>" in rss, TYPE_CHECKING or _coconut_assert_msg('"<guid>example.org/example.md</guid>" in rss', 'rss', rss)  #882 (line in Coconut source)
    atom = _with_url(_feed(renderAtom, "valid xml")).value.itemBody  #883 (line in Coconut source)
    assert "<published>2012-10-22T14:35:24Z</published>" in atom, TYPE_CHECKING or _coconut_assert_msg('"<published>2012-10-22T14:35:24Z</published>" in atom', 'atom', atom)  #884 (line in Coconut source)
    json = _with_url(renderJson(  #885 (line in Coconut source)
        _FEED._replace(feedAuthorEmail="a@example.org"), (_coconut_op_U3c_U3e)(  #886 (line in Coconut source)
        constField("description", 'a "b"\n'), defaultContext),  #887 (line in Coconut source)
        [Item(fromFilePath("example.md"), "text"),] * 2  #888 (line in Coconut source)
        )).value.itemBody  #889 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and T.Any  #890 (line in Coconut source)
    parsed = fromJust(decode(_coconut.Annotated['T.Any', _coconut_type_expr_0], json))  #890 (line in Coconut source)
    assert [item["content_html"] for item in parsed["items"]] == ['a "b"\n',] * 2  #891 (line in Coconut source)
    assert parsed["authors"] == [{"name": "test", "url": "mailto:a@example.org"},]  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_feeds)  #876 (line in Coconut source)


def test_meta_fields() -> None:  #895 (line in Coconut source)
    context = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #896 (line in Coconut source)
        constField("root", "https://a.org"), constField("url", "/b")), defaultContext))  #897 (line in Coconut source)
    graph = _done("example.md", _filled("$og$", openGraphField("og", context)))  #899 (line in Coconut source)
    assert graph == (  #900 (line in Coconut source)
        '<meta property="og:type" content="article" />'  #901 (line in Coconut source)
        + '<meta property="og:url" content="https://a.org/b" />'  #902 (line in Coconut source)
        + '<meta property="og:title" content="An example" />')  #903 (line in Coconut source)
    card = twitterCardField("card", constField("twitter-site", "@a"))  #905 (line in Coconut source)
    assert _done("example.md", _filled("$card$", card)) == (  #906 (line in Coconut source)
        '<meta name="twitter:card" content="summary" /><meta name="twitter:site" content="@a" />')  #907 (line in Coconut source)
    jsonld = jsonldField("jsonld", (_coconut_op_U3c_U3e)(constField("title", "</script>"), defaultContext))  #909 (line in Coconut source)
    raw = _done("example.md", _filled('$jsonld("raw")$', jsonld))  #910 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and T.Any  #911 (line in Coconut source)
    assert fromJust(decode(_coconut.Annotated['T.Any', _coconut_type_expr_1], raw)) == {  #911 (line in Coconut source)
        "@context": "https://schema.org",  #912 (line in Coconut source)
        "@type": "Article",  #913 (line in Coconut source)
        "headline": "</script>",  #914 (line in Coconut source)
        "datePublished": "2012-10-22T14:35:24"}  #915 (line in Coconut source)
    embedded = _done("example.md", _filled('$jsonld("embed")$', jsonld))  #917 (line in Coconut source)
    assert embedded == f'<script type="application/ld+json">{raw}</script>', TYPE_CHECKING or _coconut_assert_msg('embedded == f\'<script type="application/ld+json">{raw}</script>\'', 'embedded', embedded)  #918 (line in Coconut source)
    assert "</script>" not in raw, TYPE_CHECKING or _coconut_assert_msg('"</script>" not in raw', 'raw', raw)  #919 (line in Coconut source)
    assert "invalid argument" in _errors("example.md", _filled('$jsonld("x")$', jsonld))[  #920 (line in Coconut source)
        0]  #921 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_meta_fields)  #895 (line in Coconut source)


def test_file_types() -> None:  #925 (line in Coconut source)
    assert [*map(fileType, [  #926 (line in Coconut source)
        "index.ipynb",  #927 (line in Coconut source)
        "index.md",  #928 (line in Coconut source)
        "about/foo.rst",  #929 (line in Coconut source)
        "posts/bananas.lhs",  #930 (line in Coconut source)
        "posts/bananas.tex.lhs",  #931 (line in Coconut source)
        "a"]),] == [  #932 (line in Coconut source)
        Jupyter(),  #934 (line in Coconut source)
        Markdown(),  #935 (line in Coconut source)
        Rst(),  #936 (line in Coconut source)
        LiterateHaskell(Markdown()),  #937 (line in Coconut source)
        LiterateHaskell(LaTeX()),  #938 (line in Coconut source)
        Binary()]  #939 (line in Coconut source)


# Compilers


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_types)  #925 (line in Coconut source)


def test_alternatives() -> None:  #946 (line in Coconut source)
    no, bad = noResult("nothing here"), Compiler.__fail__("a mistake")  #947 (line in Coconut source)
    assert _done("a", (_coconut_op_U3e_U3e_U3e_U3d)(((_coconut_op_U3c_U7c_U3e)(no, pure(1))), (lambda x: pure(x + 1)))) == 2  #948 (line in Coconut source)
    assert _errors("a", (_coconut_op_U3c_U7c_U3e)(no, bad)) == ["a mistake",]  #949 (line in Coconut source)
    assert _errors("a", (_coconut_op_U3c_U7c_U3e)(bad, no)) == ["a mistake",]  #950 (line in Coconut source)
    assert _errors("a", (_coconut_op_U3c_U7c_U3e)(no, no)) == ["nothing here", "nothing here"]  #951 (line in Coconut source)
    assert _errors("a", (_coconut_op_U3c_U7c_U3e)(bad, bad)) == ["a mistake", "a mistake"]  #952 (line in Coconut source)
    assert _done("a", compilerTry(withErrorMessage("while testing", bad))).x.messages == [  #953 (line in Coconut source)
        "while testing", "a mistake"]  #954 (line in Coconut source)
    assert _errors("a", unsafeCompiler(IO(lambda: 1 // 0)))[0].startswith(  #956 (line in Coconut source)
        "ZeroDivisionError")  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #946 (line in Coconut source)


def test_long_compilers() -> None:  #961 (line in Coconut source)
    assert (  #962 (line in Coconut source)
        _done(  #963 (line in Coconut source)
            "a",  #964 (line in Coconut source)
            reduce(  #965 (line in Coconut source)
                lambda m, _: (_coconut_op_U3e_U3e_U3e_U3d)(m, (lambda x: pure(x + 1))),  #966 (line in Coconut source)
                range(5000),  #967 (line in Coconut source)
                (asTypeOf)(pure(0), _UNIT)))  #968 (line in Coconut source)
        == 5000)  #971 (line in Coconut source)
    assert len(_done("a", mapM(makeItem, range(3000)))) == 3000  #973 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_compilers)  #961 (line in Coconut source)


_UNIT: Compiler[T.Any] = Compiler.__pure__(0)  #976 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #976 (line in Coconut source)


def test_markdown() -> None:  #979 (line in Coconut source)
    _write_file(  #980 (line in Coconut source)
        "a.md",  #981 (line in Coconut source)
        "# A *title*\n\n\"Quoted\" -- ~~gone~~ H~2~O^[note]^\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")  #982 (line in Coconut source)
    html = _done("a.md", markdownCompiler).itemBody  #984 (line in Coconut source)
    assert '<h1 id="a-title">A <em>title</em></h1>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<h1 id="a-title">A <em>title</em></h1>\' in html', 'html', html)  #985 (line in Coconut source)
    assert "“Quoted” – <del>gone</del>" in html, TYPE_CHECKING or _coconut_assert_msg('"\u201cQuoted\u201d \u2013 <del>gone</del>" in html', 'html', html)  #986 (line in Coconut source)
    assert "<td>1</td>" in html, TYPE_CHECKING or _coconut_assert_msg('"<td>1</td>" in html', 'html', html)  #987 (line in Coconut source)
    _write_file("a.html", "<p>as it is")  #988 (line in Coconut source)
    assert _done("a.html", markdownCompiler).itemBody == "<p>as it is"  #989 (line in Coconut source)
    assert "I don't know how to read" in _errors("images/favicon.ico", markdownCompiler)[  #990 (line in Coconut source)
        0]  #991 (line in Coconut source)
    assert _done("example.md", markdownCompilerWithTransform(  #993 (line in Coconut source)
        hakyllSyntaxSpec, _coconut_partial(addAttribute, ("class", "new"))  #994 (line in Coconut source)
        )).itemBody == '<p class="new">This is an example.</p>\n'  #995 (line in Coconut source)


# Rules


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_markdown)  #979 (line in Coconut source)


def test_rules() -> None:  #1001 (line in Coconut source)
    ref = unIO(newIORef(False))  #1002 (line in Coconut source)
    rules = allOf(  #1003 (line in Coconut source)
        match_("*.md", route(setExtension("html")), compile_(copyFileCompiler)),  #1004 (line in Coconut source)
        preprocess(writeIORef(ref, True)),  #1005 (line in Coconut source)
        match_("*.md", version("raw", route(idRoute), compile_(getResourceString))),  #1006 (line in Coconut source)
        version("metadataMatch", matchMetadata(  #1007 (line in Coconut source)
            "*.md",  #1008 (line in Coconut source)
            lambda metadata: lookupString("subblog", metadata) == Just("food"),  #1009 (line in Coconut source)
            route(customRoute(lambda name: "food/" + toFilePath(name))),  #1010 (line in Coconut source)
            compile_(getResourceString))),  #1011 (line in Coconut source)
        version("nav", match_(  #1013 (line in Coconut source)
            fromList(["example.md",]), route(idRoute), compile_(copyFileCompiler))),  #1014 (line in Coconut source)
        match_(  #1016 (line in Coconut source)
            "*.md",  #1017 (line in Coconut source)
            version("mv1", route(setExtension("mv1")), compile_(getResourceString)),  #1018 (line in Coconut source)
            version("mv2", route(setExtension("mv2")), compile_(getResourceString))))  #1019 (line in Coconut source)
    provider = _provider()  #1022 (line in Coconut source)
    rule_set = unIO(runRules(rules, provider))  #1023 (line in Coconut source)
    route_of = lambda name: unIO(runRoutes(rule_set.rulesRoutes, provider, name))[0]  #1024 (line in Coconut source)
    assert frozenset((name for name, _ in rule_set.rulesCompilers)) == frozenset([  #1025 (line in Coconut source)
        fromFilePath("example.md"), *[  #1026 (line in Coconut source)
            _version(v, "example.md")  #1028 (line in Coconut source)
            for v in ("raw", "metadataMatch", "nav", "mv1", "mv2")],  #1029 (line in Coconut source)
        fromFilePath("russian.md"),  #1031 (line in Coconut source)
        *[_version(v, "russian.md") for v in ("raw", "mv1", "mv2")]])  #1032 (line in Coconut source)
    assert [route_of(_version(v, "example.md")) for v in ("raw", "nav", "mv1", "mv2", "metadataMatch")] == [  #1034 (line in Coconut source)
        Just("example.md"), Just("example.md"), Just("example.mv1"), Just("example.mv2"),  #1035 (line in Coconut source)
        Just("food/example.md")]  #1036 (line in Coconut source)
    assert route_of(fromFilePath("example.md")) == Just("example.html")  #1038 (line in Coconut source)
    assert unIO(readIORef(ref))  #1039 (line in Coconut source)


# Whole sites


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rules)  #1001 (line in Coconut source)


def test_run() -> None:  #1045 (line in Coconut source)
    @do  #1046 (line in Coconut source)
    async def partial() -> Compiler[Item[str]]:  #1047 (line in Coconut source)
        example = await loadSnapshotBody("example.md", "raw")  #1048 (line in Coconut source)
        return (_coconut_op_U3e_U3e_U3e_U3d)(makeItem(example), _coconut_partial(loadAndApplyTemplate,  #1049 (line in Coconut source)
            "partial.html", defaultContext))  #1050 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(partial, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1046 (line in Coconut source)


    @do  #1053 (line in Coconut source)
    async def bodies() -> Compiler[Item[str]]:  #1054 (line in Coconut source)
        items = await loadAllSnapshots("*.md", "raw", str)  #1055 (line in Coconut source)
        return makeItem("".join((item.itemBody for item in items)))  #1056 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodies, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1053 (line in Coconut source)


    rules = allOf(  #1058 (line in Coconut source)
        match_("images/*", route(idRoute), compile_(copyFileCompiler)),  #1059 (line in Coconut source)
        match_("*.md", route(setExtension("html")), compile_((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e_U3d)(  #1060 (line in Coconut source)
            getResourceBody, _coconut_partial(saveSnapshot, "raw")), _paragraphs))),  #1061 (line in Coconut source)
        match_(  #1063 (line in Coconut source)
            fromList(["partial.html", "partial-helper.html"]), compile_(templateCompiler)),  #1064 (line in Coconut source)
        create("partial.html.out", route(idRoute), compile_(partial())),  #1066 (line in Coconut source)
        create(["bodies.txt",], route(idRoute), compile_(bodies())))  #1067 (line in Coconut source)
    code, messages = _run(rules)  #1069 (line in Coconut source)
    assert _failures(messages) == []  #1070 (line in Coconut source)
    assert code == ExitSuccess()  #1071 (line in Coconut source)
    assert _site("images/favicon.ico") == "not really an icon"  #1072 (line in Coconut source)
    assert _site("example.html") == "<p>This is an example.</p>"  #1073 (line in Coconut source)
    assert _site("bodies.txt").splitlines()[0] == "This is an example."  #1074 (line in Coconut source)
    assert _site("partial.html.out") == _FILES["partial.html.out"]  #1075 (line in Coconut source)
    # nothing has changed
    assert _made(_run(rules)[1]) == []  #1077 (line in Coconut source)
    # only what depends on a file is made again
    _write_file("partial-helper.html", "changed $body$")  #1079 (line in Coconut source)
    assert _made(_run(rules)[1]) == ["partial-helper.html", "partial.html.out"]  #1080 (line in Coconut source)
    assert "changed This is an example." in _site("partial.html.out")  #1081 (line in Coconut source)
    _write_file("russian.md", "Another.")  #1082 (line in Coconut source)
    _, dry = _run(rules, RunModePrintOutOfDate())  #1083 (line in Coconut source)
    assert [text for _, text in dry if text.endswith((".txt", ".md"))] == [  #1084 (line in Coconut source)
        "  bodies.txt", "  russian.md"]  #1085 (line in Coconut source)
    assert _made(_run(rules)[1]) == ["bodies.txt", "russian.md"]  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_run)  #1045 (line in Coconut source)


def test_many_rules(monkeypatch: T.Any) -> None:  #1090 (line in Coconut source)
    """In several threads, which need items that others are still making."""  #1091 (line in Coconut source)
    monkeypatch.setattr(Runtime, "getNumCapabilities", (asTypeOf)(pure(4), IO(lambda: 1)))  #1092 (line in Coconut source)
    slow = lambda i: (_coconut_op_U3e_U3e_U3e_U3d)(unsafeCompiler(IO(lambda: _time.sleep(0.001) or str(i))), makeItem)  #1093 (line in Coconut source)
    both = lambda i: loadAll([f"s{i}", f"s{(i * 7 + 3) % 400}"], str).__bind__(  #1094 (line in Coconut source)
        lambda items: makeItem(",".join((item.itemBody for item in items))))  #1095 (line in Coconut source)
    code, messages = _run(allOf(  #1097 (line in Coconut source)
        *[create(f"a{i:03}", route(idRoute), compile_(both(i))) for i in range(400)],  #1098 (line in Coconut source)
        *[create(f"s{i}", route(idRoute), compile_(slow(i))) for i in range(400)]))  #1099 (line in Coconut source)
    assert (code, _failures(messages), len(_made(messages))) == (ExitSuccess(), [], 800)  #1101 (line in Coconut source)
    assert _site("a005") == "38,5"  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_rules)  #1090 (line in Coconut source)


def test_many_tags() -> None:  #1105 (line in Coconut source)
    consume(  #1106 (line in Coconut source)
        (_write_file(f"p/{i}.md", f"---\ntags: t{i}, all\n---\n") for i in range(1200)))  #1107 (line in Coconut source)

    @do  #1110 (line in Coconut source)
    async def site() -> Rules[Unit]:  #1111 (line in Coconut source)
        await match_("p/*", compile_(getResourceBody))  #1112 (line in Coconut source)
        tags = await buildTags("p/*", lambda tag: f"{tag}.txt")  #1113 (line in Coconut source)
        await tagsRules(tags, lambda _, pattern: allOf(  #1114 (line in Coconut source)
            route(idRoute),  #1115 (line in Coconut source)
            compile_(getMatches(pattern).__bind__(_coconut_base_compose(len, (str, 0, False), (makeItem, 0, False))))))  #1116 (line in Coconut source)
        return create(  #1118 (line in Coconut source)
            "tag.txt", route(idRoute), compile_(makeItem(str(len(tags.tagsMap)))))  #1119 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(site, None, lambda: {"Rules": lambda: Rules, "Unit": lambda: Unit})  #1110 (line in Coconut source)


    assert _failures(_run(site())[1]) == []  #1122 (line in Coconut source)
    assert (_site("tag.txt"), _site("all.txt"), _site("t9.txt")) == ("1201", "1200", "1")  #1123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_tags)  #1105 (line in Coconut source)


def test_first_rule_counts() -> None:  #1126 (line in Coconut source)
    _run(allOf(  #1127 (line in Coconut source)
        match_(  #1128 (line in Coconut source)
            "images/favicon.ico",  #1129 (line in Coconut source)
            route(gsubRoute("images/", lambda _: "")),  #1130 (line in Coconut source)
            compile_(makeItem("Test"))),  #1131 (line in Coconut source)
        match_("images/**", route(idRoute), compile_(copyFileCompiler))))  #1133 (line in Coconut source)
    assert _site("favicon.ico") == "Test"  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_first_rule_counts)  #1126 (line in Coconut source)


@pytest.mark.parametrize("snapshot", ["_final", "raw"])  #1138 (line in Coconut source)
def test_cycles(snapshot: str) -> None:  #1139 (line in Coconut source)
    other = lambda name: (_coconut_op_U3e_U3e_U3e_U3d)(loadSnapshotBody(name, snapshot), makeItem)  #1140 (line in Coconut source)
    code, messages = _run(allOf(  #1141 (line in Coconut source)
        create("1", route(idRoute), compile_(other("2"))),  #1142 (line in Coconut source)
        create("2", route(idRoute), compile_(other("1")))))  #1143 (line in Coconut source)
    assert code == ExitFailure(1)  #1145 (line in Coconut source)
    assert (  #1146 (line in Coconut source)
        len([text for text in _failures(messages) if "Dependency cycles:" in text]) == 1)  #1147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cycles)  #1138 (line in Coconut source)


def test_snapshots_in_a_cycle() -> None:  #1151 (line in Coconut source)
    @do  #1152 (line in Coconut source)
    async def post() -> Compiler[Item[str]]:  #1153 (line in Coconut source)
        item = await ((_coconut_op_U3e_U3e_U3e_U3d)(markdownCompiler, _coconut_partial(saveSnapshot, "content")))  #1154 (line in Coconut source)
        footer = await loadBody("footer.html")  #1155 (line in Coconut source)
        return (_coconut_op_U3e_U3e_U3e_U3d)(loadAndApplyTemplate(  #1156 (line in Coconut source)
            "template-empty.html", (_coconut_op_U3c_U3e)(constField("footer", footer), defaultContext), item),  #1157 (line in Coconut source)
            relativizeUrls)  #1158 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(post, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1152 (line in Coconut source)


    @do  #1160 (line in Coconut source)
    async def footer() -> Compiler[Item[str]]:  #1161 (line in Coconut source)
        posts = await ((_coconut_op_U3e_U3e_U3e_U3d)(loadAllSnapshots("posts/*", "content"), recentFirst))  #1162 (line in Coconut source)
        context = (_coconut_op_U3c_U3e)(listField("posts", defaultContext, pure(posts[:5])), defaultContext)  #1163 (line in Coconut source)
        return (_coconut_op_U3e_U3e_U3e_U3d)(makeItem(""), _coconut_partial(loadAndApplyTemplate, "template-empty.html", context))  #1164 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(footer, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1160 (line in Coconut source)


    assert _run(allOf(  #1166 (line in Coconut source)
        match_("posts/*", route(setExtension("html")), compile_(post())),  #1167 (line in Coconut source)
        create("footer.html", compile_(footer())),  #1168 (line in Coconut source)
        create("template-empty.html", compile_(templateCompiler))  #1169 (line in Coconut source)
        ))[0] == ExitSuccess()  #1170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_snapshots_in_a_cycle)  #1151 (line in Coconut source)


def test_snapshots_of_each_other() -> None:  #1173 (line in Coconut source)
    save = lambda text, name: (_coconut_op_U3e_U3e_U3e_U3d)(makeItem(text), _coconut_partial(saveSnapshot, name))  #1174 (line in Coconut source)

    @do  #1176 (line in Coconut source)
    async def one() -> Compiler[Item[str]]:  #1177 (line in Coconut source)
        await save("one-one", "one")  #1178 (line in Coconut source)
        await loadSnapshotBody("two.html", "two")  #1179 (line in Coconut source)
        await save("one-three", "three")  #1180 (line in Coconut source)
        return save("one-two", "two")  #1181 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1176 (line in Coconut source)


    @do  #1183 (line in Coconut source)
    async def two() -> Compiler[Item[str]]:  #1184 (line in Coconut source)
        await loadSnapshotBody("one.html", "one")  #1185 (line in Coconut source)
        await save("two-two", "two")  #1186 (line in Coconut source)
        text = await loadSnapshotBody("one.html", "two")  #1187 (line in Coconut source)
        return makeItem(text)  #1188 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(two, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "str": lambda: str})  #1183 (line in Coconut source)


    assert _run(allOf(  #1190 (line in Coconut source)
        create("one.html", route(idRoute), compile_(one())),  #1191 (line in Coconut source)
        create("two.html", route(idRoute), compile_(two()))  #1192 (line in Coconut source)
        ))[0] == ExitSuccess()  #1193 (line in Coconut source)
    assert _site("two.html") == "one-two"  #1194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_snapshots_of_each_other)  #1173 (line in Coconut source)


def test_multiple_writes() -> None:  #1197 (line in Coconut source)
    code, messages = _run(allOf(  #1198 (line in Coconut source)
        match_("*.md", route(setExtension("html")), compile_(getResourceBody)),  #1199 (line in Coconut source)
        match_(  #1200 (line in Coconut source)
            "*.md",  #1201 (line in Coconut source)
            version("nav", route(setExtension("html")), compile_(getResourceBody)))))  #1202 (line in Coconut source)
    assert code == ExitFailure(1)  #1205 (line in Coconut source)
    assert any(("multiple writes" in text for text in _failures(messages)))  #1206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multiple_writes)  #1197 (line in Coconut source)


class _Unwritable(_coconut.collections.namedtuple("_Unwritable", ())):  #1209 (line in Coconut source)
    __slots__ = ()  #1209 (line in Coconut source)
    _coconut_is_data = True  #1209 (line in Coconut source)
    __match_args__ = ()  #1209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1209 (line in Coconut source)
    def __eq__(self, other):  #1209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1209 (line in Coconut source)
    def __hash__(self):  #1209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1209 (line in Coconut source)
    if not TYPE_CHECKING:  #1209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1209 (line in Coconut source)

    @_coconut_tco  #1210 (line in Coconut source)
    def __write__(self, path: str) -> IO[T.Any]:  #1210 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: 1 // 0)  #1210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1210 (line in Coconut source)

def test_failures_are_not_forgotten() -> None:  #1213 (line in Coconut source)
    @_coconut_tco  #1214 (line in Coconut source)
    def _coconut_lambda_1(text: Item[str]):  #1214 (line in Coconut source)
        if "bad" in text.itemBody:  #1214 (line in Coconut source)
            return _coconut_tail_call_of(fail)("bad")  #1214 (line in Coconut source)
        return _coconut_tail_call_of(pure)(text)  #1214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Item": lambda: Item, "str": lambda: str})  #1214 (line in Coconut source)



    fragile = _coconut_lambda_1  #1214 (line in Coconut source)
    rules = match_("*.md", route(idRoute), compile_((_coconut_op_U3e_U3e_U3e_U3d)(getResourceBody, fragile)))  #1217 (line in Coconut source)
    assert _run(rules)[0] == ExitSuccess()  #1218 (line in Coconut source)
    _write_file("example.md", "bad news")  #1219 (line in Coconut source)
    assert _run(rules)[0] == ExitFailure(1)  #1220 (line in Coconut source)
    assert _run(rules)[0] == ExitFailure(1)  #1221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures_are_not_forgotten)  #1213 (line in Coconut source)


def test_errors_while_writing() -> None:  #1224 (line in Coconut source)
    code, messages = _run(  #1225 (line in Coconut source)
        match_("*.md", route(idRoute), compile_(makeItem(_Unwritable()))))  #1226 (line in Coconut source)
    assert code == ExitFailure(1)  #1228 (line in Coconut source)
    assert any(("ZeroDivisionError" in text for text in _failures(messages)))  #1229 (line in Coconut source)
    assert "Success" not in [text for _, text in messages]  #1230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_while_writing)  #1224 (line in Coconut source)


def test_other_errors() -> None:  #1233 (line in Coconut source)
    errors = lambda rules: "\n".join(_failures(_run(rules)[1]))  #1234 (line in Coconut source)
    assert "was not found in the cache" in errors(create("a", compile_(load("b"))))  #1235 (line in Coconut source)
    wrong = allOf(  #1236 (line in Coconut source)
        create("a", compile_(makeItem("text"))),  #1237 (line in Coconut source)
        create("b", compile_((_coconut_op_U3e_U3e_U3e_U3d)(loadBody("a", int), makeItem))))  #1238 (line in Coconut source)
    assert "expected int but got str" in errors(wrong)  #1240 (line in Coconut source)
    assert "you probably want to call makeItem" in errors(  #1241 (line in Coconut source)
        create("c", compile_(pure(Item(fromFilePath("d"), "")))))  #1242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_errors)  #1233 (line in Coconut source)


def test_always_out_of_date() -> None:  #1246 (line in Coconut source)
    rules = allOf(  #1247 (line in Coconut source)
        create("a", compile_((_coconut_op_U3e_U3e_U3e_U3d)(recompilingUnsafeCompiler(IO(lambda: 1)), makeItem))),  #1248 (line in Coconut source)
        create("b", compile_(makeItem(1))),  #1249 (line in Coconut source)
        rulesExtraDependencies(  #1250 (line in Coconut source)
            [contentDependency(IdentifierDependency(fromFilePath("a"))),],  #1251 (line in Coconut source)
            create("c", compile_(makeItem(1)))))  #1252 (line in Coconut source)
    assert _made(_run(rules)[1]) == ["a", "b", "c"]  #1255 (line in Coconut source)
    assert _made(_run(rules)[1]) == ["a", "c"]  #1256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_always_out_of_date)  #1246 (line in Coconut source)


def test_tags() -> None:  #1259 (line in Coconut source)
    consume(starmap(_write_file, [  #1260 (line in Coconut source)
        ("notes/a.md", "---\ntags: x, w\n---\nA"),  #1261 (line in Coconut source)
        ("notes/b.md", "---\ntags: [w, Z]\n---\nB")]))  #1262 (line in Coconut source)

    @do  #1265 (line in Coconut source)
    async def site() -> Rules[Unit]:  #1266 (line in Coconut source)
        tags = await buildTags("notes/*", lambda tag: f"tags/{tag}.html")  #1267 (line in Coconut source)
        await tagsRules(tags, lambda tag, pattern: allOf(  #1268 (line in Coconut source)
            route(idRoute),  #1269 (line in Coconut source)
            compile_((_coconut_op_U3e_U3e_U3e_U3d)(loadAll(pattern), (lambda items: makeItem(  #1270 (line in Coconut source)
                tag + ":" + "".join((item.itemBody for item in items))))))))  #1271 (line in Coconut source)
        await match_("notes/*", route(setExtension("html")), compile_((_coconut_op_U3e_U3e_U3e_U3d)(  #1274 (line in Coconut source)
            getResourceBody,  #1275 (line in Coconut source)
            _coconut_partial(applyTemplate, readTemplate("$tags$"), tagsField("tags", tags)))))  #1276 (line in Coconut source)
        return create("tags.html", route(idRoute), compile_((_coconut_op_U3e_U3e_U3e_U3d)(  #1278 (line in Coconut source)
            renderTagList(sortTagsBy(caseInsensitiveTags, tags)), makeItem)))  #1279 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(site, None, lambda: {"Rules": lambda: Rules, "Unit": lambda: Unit})  #1265 (line in Coconut source)


    assert _failures(_run(site())[1]) == []  #1282 (line in Coconut source)
    link = lambda tag: (  #1283 (line in Coconut source)
        f'<a title="All pages tagged &#39;{tag}&#39;." href="/tags/{tag}.html" rel="tag">{tag}</a>')  #1284 (line in Coconut source)
    assert _site("notes/a.html") == ", ".join([link("x"), link("w")])  #1286 (line in Coconut source)
    assert _site("tags/x.html") == "x:" + _site("notes/a.html")  #1287 (line in Coconut source)
    assert _site("tags.html") == (  #1288 (line in Coconut source)
        '<a href="/tags/w.html" rel="tag">w (2)</a>, <a href="/tags/x.html" rel="tag">x (1)</a>, '  #1289 (line in Coconut source)
        + '<a href="/tags/Z.html" rel="tag">Z (1)</a>')  #1290 (line in Coconut source)
    _write_file("notes/c.md", "---\ntags: x\n---\nC")  #1292 (line in Coconut source)
    assert "tags/x.html" in _made(_run(site())[1])  #1293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tags)  #1259 (line in Coconut source)


def test_paginate() -> None:  #1296 (line in Coconut source)
    names = [f"notes/{i}.md" for i in range(5)]  #1297 (line in Coconut source)
    consume(map(_coconut_complex_partial(_write_file, {1: "note"}, 2, ()), names))  #1298 (line in Coconut source)
    page = readTemplate(  #1299 (line in Coconut source)
        "$currentPageNum$/$numPages$$if(previousPageUrl)$ <$previousPageUrl$$endif$$if(nextPageUrl)$"  #1300 (line in Coconut source)
        + " >$nextPageUrl$$endif$ $for(allPages)$$if(isCurrent)$[$num$]$else$$num$$endif$$sep$,$endfor$")  #1301 (line in Coconut source)

    @do  #1304 (line in Coconut source)
    async def site() -> Rules[Unit]:  #1305 (line in Coconut source)
        pages = await buildPaginateWith(  #1306 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(paginateEvery, 2), (pure, 0, False)), "notes/*", lambda number: f"blog/{number}.html")  #1307 (line in Coconut source)
        return paginateRules(pages, lambda number, _: allOf(route(idRoute), compile_((_coconut_op_U3e_U3e_U3e_U3d)(  #1309 (line in Coconut source)
            makeItem(""), _coconut_partial(applyTemplate, page, paginateContext(pages, number))))))  #1310 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(site, None, lambda: {"Rules": lambda: Rules, "Unit": lambda: Unit})  #1304 (line in Coconut source)


    assert _failures(_run(site())[1]) == []  #1313 (line in Coconut source)
    assert [_site(f"blog/{i}.html") for i in (1, 2, 3)] == [  #1314 (line in Coconut source)
        "1/3 >/blog/2.html [1],2,3",  #1315 (line in Coconut source)
        "2/3 </blog/1.html >/blog/3.html 1,[2],3",  #1316 (line in Coconut source)
        "3/3 </blog/2.html 1,2,[3]"]  #1317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paginate)  #1296 (line in Coconut source)


def test_redirects() -> None:  #1321 (line in Coconut source)
    assert _run(createRedirects([("old.html", "/new.html"),]))[0] == ExitSuccess()  #1322 (line in Coconut source)
    assert '<meta http-equiv="refresh" content="0; url=/new.html">' in _site("old.html")  #1323 (line in Coconut source)
    assert raised(lambda: _run(createRedirects([("a", "/b"), ("a", "/c")]))) is not None  #1324 (line in Coconut source)
    assert raised(lambda: _run(createRedirects([("a", "a"),]))) is not None  #1325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #1321 (line in Coconut source)


def test_tmp_files() -> None:  #1328 (line in Coconut source)
    @do  #1329 (line in Coconut source)
    async def made() -> Compiler[Item[T.Any]]:  #1330 (line in Coconut source)
        file = await newTmpFile("a.txt")  #1331 (line in Coconut source)
        await unsafeCompiler(IO(lambda: pathlib.Path(file.path).write_text("made")))  #1332 (line in Coconut source)
        return makeItem(file)  #1333 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"Compiler": lambda: Compiler, "Item": lambda: Item, "T": lambda: T})  #1329 (line in Coconut source)


    assert _run(create("a.txt", route(idRoute), compile_(made())))[0] == ExitSuccess()  #1335 (line in Coconut source)
    assert _site("a.txt") == "made"  #1336 (line in Coconut source)
    assert not os.path.exists("_testtmp")  #1337 (line in Coconut source)


# The program


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tmp_files)  #1328 (line in Coconut source)


def _command(*args: str) -> Options:  #1343 (line in Coconut source)
    return T.cast(  #1343 (line in Coconut source)
        T.Any, defaultParserPure(_CONFIG, args)  #1344 (line in Coconut source)
        ).value  #1345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #1343 (line in Coconut source)


def test_command_line() -> None:  #1348 (line in Coconut source)
    assert _command("build") == Options(False, Build(RunModeNormal()))  #1349 (line in Coconut source)
    assert _command("-v", "build", "--dry-run") == Options(  #1350 (line in Coconut source)
        True, Build(RunModePrintOutOfDate()))  #1351 (line in Coconut source)
    assert _command("check", "--internal-links") == Options(False, Check(True))  #1353 (line in Coconut source)
    assert _command("watch", "--port", "8001", "--no-server").optCommand == Watch(  #1354 (line in Coconut source)
        "127.0.0.1", 8001, True)  #1355 (line in Coconut source)
    assert _command("server", "--host", "0.0.0.0").optCommand == Server("0.0.0.0", 8000)  #1357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_line)  #1348 (line in Coconut source)


def _main(*args: str, rules: T.Any=pure(())) -> (_coconut.typing.Tuple[T.Any, str]):  #1360 (line in Coconut source)
    with _contextlib.redirect_stdout(_io.StringIO()) as out:  #1361 (line in Coconut source)
        code = unIO(hakyllWithExitCodeAndArgs(_CONFIG, _command(*args), rules))  #1362 (line in Coconut source)
    return code, out.getvalue()  #1363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_main)  #1360 (line in Coconut source)


def test_check_and_clean() -> None:  #1366 (line in Coconut source)
    page = lambda text: create("sub/a.html", route(idRoute), compile_(makeItem(text)))  #1367 (line in Coconut source)
    good = '<a href="">1</a> <a href="a.html#x">2</a> <a href="/sub/a%2Ehtml?q">3</a> <a href="mailto:x">4</a>'  #1368 (line in Coconut source)
    assert _main("build", rules=page(good))[0] == ExitSuccess()  #1369 (line in Coconut source)
    assert _main("check", "--internal-links") == (  #1370 (line in Coconut source)
        ExitSuccess(), "Checking file _testsite/sub/a.html\n")  #1371 (line in Coconut source)
    assert (  #1373 (line in Coconut source)
        _main("rebuild", rules=page('<a href="/a.html">1</a><a href="b.html">2</a>'))[0]  #1374 (line in Coconut source)
        == ExitSuccess())  #1375 (line in Coconut source)
    code, out = _main("check", "--internal-links")  #1377 (line in Coconut source)
    assert code == ExitFailure(1)  #1378 (line in Coconut source)
    assert out.splitlines()[1:] == [  #1379 (line in Coconut source)
        '  [ERROR] Broken link to "/a.html"', '  [ERROR] Broken link to "b.html"']  #1380 (line in Coconut source)
    assert _main("clean")[0] == ExitSuccess()  #1382 (line in Coconut source)
    assert not os.path.exists("_testsite") and not os.path.exists("_teststore")  #1383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_check_and_clean)  #1366 (line in Coconut source)


def _free_port() -> int:  #1386 (line in Coconut source)
    with _socket.socket() as sock:  #1387 (line in Coconut source)
        sock.bind(("127.0.0.1", 0))  #1388 (line in Coconut source)
        return sock.getsockname()[1]  #1389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free_port)  #1386 (line in Coconut source)


def _until(ready: _coconut.typing.Callable[[], bool], tries: int=400) -> None:  #1392 (line in Coconut source)
    assert tries, "it took too long"  #1393 (line in Coconut source)
    if not ready():  #1394 (line in Coconut source)
        _time.sleep(0.05)  #1395 (line in Coconut source)
        _until(ready, tries - 1)  #1396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #1392 (line in Coconut source)


def _fetched(url: str) -> str:  #1399 (line in Coconut source)
    try:  #1400 (line in Coconut source)
        with _request.build_opener(_request.ProxyHandler({})).open(  #1401 (line in Coconut source)
            url, timeout=5  #1402 (line in Coconut source)
            ) as response:  #1403 (line in Coconut source)
            return response.read().decode()  #1404 (line in Coconut source)
    except (OSError, _HTTPException):  #1405 (line in Coconut source)
        # (it isn't ready yet, or the page is just being written)
        return ""  #1407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetched)  #1399 (line in Coconut source)


def test_watch() -> None:  #1410 (line in Coconut source)
    port = _free_port()  #1411 (line in Coconut source)
    rules = match_("*.md", route(setExtension("html")), compile_(getResourceBody))  #1412 (line in Coconut source)
    logger, _ = unIO(Logger.newInMem)  #1413 (line in Coconut source)
    before = frozenset(_threading.enumerate())  #1414 (line in Coconut source)
    watching = unIO(forkIO(  #1415 (line in Coconut source)
        Commands.watch(_CONFIG, logger, "127.0.0.1", port, True, rules)))  #1416 (line in Coconut source)
    url = f"http://127.0.0.1:{port}/example.html"  #1418 (line in Coconut source)
    try:  #1419 (line in Coconut source)
        _until(lambda: "This is an example." in _fetched(url))  #1420 (line in Coconut source)
        _time.sleep(0.3)  #1421 (line in Coconut source)
        _write_file("example.md", "Something new.")  #1422 (line in Coconut source)
        _until(lambda: "Something new." in _fetched(url))  #1423 (line in Coconut source)
    finally:  #1424 (line in Coconut source)
        unIO(killThread(watching))  #1425 (line in Coconut source)
    # everything that it started has stopped
    _until(lambda: frozenset(_threading.enumerate()) <= before)  #1427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_watch)  #1410 (line in Coconut source)
