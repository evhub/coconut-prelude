#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3c711d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_lsp_editor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for the example language's server, which runs as a program of its own.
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



import sys  #5 (line in Coconut source)
from tempfile import TemporaryDirectory  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.examples.editor import problems  #13 (line in Coconut source)
from prelude.examples.editor import value_on  #13 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import fullLatestClientCaps  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of parameters)  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of parameters)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of parameters)  #15 (line in Coconut source)
from prelude.Language.LSP.Test import MessageSendError  #16 (line in Coconut source)
from prelude.Language.LSP.Test import Session  #16 (line in Coconut source)
from prelude.Language.LSP.Test import UnexpectedServerTermination  #16 (line in Coconut source)
from prelude.Language.LSP.Test import changeDoc  #16 (line in Coconut source)
from prelude.Language.LSP.Test import createDoc  #16 (line in Coconut source)
from prelude.Language.LSP.Test import defaultConfig  #16 (line in Coconut source)
from prelude.Language.LSP.Test import getCompletions  #16 (line in Coconut source)
from prelude.Language.LSP.Test import getDefinitions  #16 (line in Coconut source)
from prelude.Language.LSP.Test import getDocumentSymbols  #16 (line in Coconut source)
from prelude.Language.LSP.Test import getHover  #16 (line in Coconut source)
from prelude.Language.LSP.Test import runSessionWithConfig  #16 (line in Coconut source)
from prelude.Language.LSP.Test import waitForDiagnostics  #16 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)

PROGRAM = """-- 𐐀 doubles
let y = 2 in y
double = \\x -> x * 2
{- 𐐀 -} double nothing
double 21
"""  #37 (line in Coconut source)


def test_problems():  #40 (line in Coconut source)
    assert [tuple(p) for p in problems("x = 1\ny = x + )\nz")] == [  #41 (line in Coconut source)
        (1, 8, 9, "unexpected ')'\nexpecting '(', integer, or variable"),  #42 (line in Coconut source)
        (2, 0, 1, "no variable z")]  #43 (line in Coconut source)



def test_values():  #47 (line in Coconut source)
    assert [value_on(PROGRAM, i) for i in range(5)] == [  #48 (line in Coconut source)
        None,  #49 (line in Coconut source)
        "it = 2",  #50 (line in Coconut source)
        "double = a function",  #51 (line in Coconut source)
        "no variable nothing",  #52 (line in Coconut source)
        "it = 42"]  #53 (line in Coconut source)



@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def _session() -> Session[T.Any]:  #58 (line in Coconut source)
    doc = await createDoc("double.fun", "language", PROGRAM)  #59 (line in Coconut source)
    found = await waitForDiagnostics  #60 (line in Coconut source)
    hover = await getHover(doc, Position(4, 1))  #61 (line in Coconut source)
    names = await getCompletions(doc, Position(4, 0))  #62 (line in Coconut source)
    place: T.Any = await getDefinitions(doc, Position(4, 3))  #63 (line in Coconut source)
    symbols = await getDocumentSymbols(doc)  #64 (line in Coconut source)
    await changeDoc(  #65 (line in Coconut source)
        doc, [TextDocumentContentChangePartial(mkRange(3, 16, 3, 23), "3"),])  #66 (line in Coconut source)
    fixed = await waitForDiagnostics  #68 (line in Coconut source)
    forever_ = "(\\x -> x x) (\\x -> x x)"  #69 (line in Coconut source)
    await changeDoc(  #70 (line in Coconut source)
        doc, [TextDocumentContentChangePartial(mkRange(4, 0, 4, 9), forever_),])  #71 (line in Coconut source)
    endless = await getHover(doc, Position(4, 1))  #73 (line in Coconut source)
    return pure((found, hover, names, place.range_, symbols, fixed, endless))  #74 (line in Coconut source)



def test_editor():  #77 (line in Coconut source)
    with TemporaryDirectory() as root:  #78 (line in Coconut source)
        found, hover, names, place, symbols, fixed, endless = unIO(  #79 (line in Coconut source)
            runSessionWithConfig(  #80 (line in Coconut source)
                defaultConfig._replace(messageTimeout=60),  #81 (line in Coconut source)
                f"{sys.executable} -m prelude.examples.editor",  #82 (line in Coconut source)
                fullLatestClientCaps,  #83 (line in Coconut source)
                root,  #84 (line in Coconut source)
                _session()))  #85 (line in Coconut source)
    assert [(d.range_, d.message, d.severity) for d in found] == [  #88 (line in Coconut source)
        (mkRange(3, 16, 3, 23), "no variable nothing", Just(DiagnosticSeverity.Error)),]  #89 (line in Coconut source)
    assert hover == Hover(mkMarkdownCodeBlock("haskell", "it = 42"))  #91 (line in Coconut source)
    assert [item.label for item in names][:3] == ["double", "it", "else"]  #92 (line in Coconut source)
    assert place == mkRange(2, 0, 2, 20)  #93 (line in Coconut source)
    assert (isinstance)(symbols, Right)  #94 (line in Coconut source)
    assert [(s.name, s.kind) for s in symbols.x] == [("double", SymbolKind.Function),]  #95 (line in Coconut source)
    assert fixed == []  #96 (line in Coconut source)
    assert endless is None, TYPE_CHECKING or _coconut_assert_msg('endless is None', 'endless', endless)  #97 (line in Coconut source)



def test_server_that_ends_by_itself():  #100 (line in Coconut source)
    exc = raised(  #101 (line in Coconut source)
        lambda: unIO(  #102 (line in Coconut source)
            runSessionWithConfig(  #103 (line in Coconut source)
                defaultConfig._replace(messageTimeout=60),  #104 (line in Coconut source)
                f"{sys.executable} -m prelude.examples",  #105 (line in Coconut source)
                fullLatestClientCaps,  #106 (line in Coconut source)
                ".",  #107 (line in Coconut source)
                _session())))  #108 (line in Coconut source)
    # if it has ended by then, sending it the first message is what fails
    assert (isinstance)(exc, (UnexpectedServerTermination, MessageSendError))  #113 (line in Coconut source)
