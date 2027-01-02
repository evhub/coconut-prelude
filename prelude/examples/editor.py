#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf32c962d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/examples/editor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What an editor needs to know about programs in the example language
(prelude.examples.language), as a language server (lsp): what's wrong with them,
which names there are, where they're from, and, under the pointer, the value of
what's on a line.

    python -m prelude.examples.editor

An editor starts that command for a kind of file, and talks to it through stdin
and stdout. Every line of a file is an expression, or a definition that the lines
below can use, such as double = \\x -> x * 2.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re  #14 (line in Coconut source)
import sys  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import liftIO  #18 (line in Coconut source)
from prelude.base.classes import mconcat  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import either  #21 (line in Coconut source)
from prelude.base.types import maybe  #21 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #31 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #31 (line in Coconut source)
from prelude.Control.Exception import try_  #32 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #33 (line in Coconut source)
from prelude.examples.language import App  #34 (line in Coconut source)
from prelude.examples.language import Env  #34 (line in Coconut source)
from prelude.examples.language import Expr  #34 (line in Coconut source)
from prelude.examples.language import Function  #34 (line in Coconut source)
from prelude.examples.language import If  #34 (line in Coconut source)
from prelude.examples.language import Lam  #34 (line in Coconut source)
from prelude.examples.language import Let  #34 (line in Coconut source)
from prelude.examples.language import Lit  #34 (line in Coconut source)
from prelude.examples.language import Op  #34 (line in Coconut source)
from prelude.examples.language import Var  #34 (line in Coconut source)
from prelude.examples.language import defined  #34 (line in Coconut source)
from prelude.examples.language import end  #34 (line in Coconut source)
from prelude.examples.language import keywords  #34 (line in Coconut source)
from prelude.examples.language import sc  #34 (line in Coconut source)
from prelude.examples.language import statement  #34 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import partitionBySource  #51 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentCompletion  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentDefinition  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentDidChange  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentDidClose  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentDidOpen  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentDocumentSymbol  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentHover  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import CompletionItem  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import CompletionItemKind  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import Diagnostic  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import DiagnosticSeverity  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import DocumentSymbol  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import Hover  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import Location  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import Position  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import Range  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import SymbolKind  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentIdentifier  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentSyncKind  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentSyncOptions  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import mkMarkdownCodeBlock  #61 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import toNormalizedUri  #61 (line in Coconut source)
from prelude.Language.LSP.Server import Handlers  #78 (line in Coconut source)
from prelude.Language.LSP.Server import LspM  #78 (line in Coconut source)
from prelude.Language.LSP.Server import ServerDefinition  #78 (line in Coconut source)
from prelude.Language.LSP.Server import defaultOptions  #78 (line in Coconut source)
from prelude.Language.LSP.Server import getVirtualFile  #78 (line in Coconut source)
from prelude.Language.LSP.Server import notificationHandler  #78 (line in Coconut source)
from prelude.Language.LSP.Server import publishDiagnostics  #78 (line in Coconut source)
from prelude.Language.LSP.Server import requestHandler  #78 (line in Coconut source)
from prelude.Language.LSP.Server import runServer  #78 (line in Coconut source)
from prelude.Language.LSP.VFS import CodePointPosition  #89 (line in Coconut source)
from prelude.Language.LSP.VFS import VirtualFile  #89 (line in Coconut source)
from prelude.Language.LSP.VFS import codePointPositionToPosition  #89 (line in Coconut source)
from prelude.Language.LSP.VFS import positionToCodePointPosition  #89 (line in Coconut source)
from prelude.System.Timeout import timeout  #95 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #96 (line in Coconut source)
from prelude.Text.Megaparsec import parseErrorTextPretty  #96 (line in Coconut source)

# Reading a file


class Statement(_coconut.NamedTuple("Statement", [("line", 'int'), ("name", 'str'), ("expr", 'Expr')])):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('line', 'name', 'expr')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        line: int  #101 (line in Coconut source)
        name: str  #101 (line in Coconut source)
        expr: Expr  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, name, expr,) = _coconut.data_field_getters(3)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'name', 'expr'))  #101 (line in Coconut source)

class Problem(_coconut.NamedTuple("Problem", [("line", 'int'), ("start", 'int'), ("end", 'int'), ("text", 'str')])):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('line', 'start', 'end', 'text')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        line: int  #103 (line in Coconut source)
        start: int  #103 (line in Coconut source)
        end: int  #103 (line in Coconut source)
        text: str  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, start, end, text,) = _coconut.data_field_getters(4)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'start', 'end', 'text'))  #103 (line in Coconut source)


def statements(source: str) -> _coconut.typing.Sequence[Either[Problem, Statement]]:  #106 (line in Coconut source)
    """What's on each line that isn't empty."""  #107 (line in Coconut source)
    return [  #108 (line in Coconut source)
        read_line(i, line)  #109 (line in Coconut source)
        for i, line in enumerate(source.splitlines())  #110 (line in Coconut source)
        if (isinstance)(parse((_coconut_op_U2a_U3e)(sc, end), "", line), Left)]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statements)  #106 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def read_line(i: int, line: str) -> Either[Problem, Statement]:  #115 (line in Coconut source)
    _coconut_case_match_to_0 = parse((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(sc, statement), end), "", line)  #116 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #117 (line in Coconut source)
        _coconut_match_set_name_bundle = _coconut.unmatched  #117 (line in Coconut source)
        bundle = _coconut.unmatched  #117 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #117 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #117 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_match_temp_0[0]  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
    if _coconut_case_match_check_0:  #117 (line in Coconut source)
        bundle = _coconut_match_set_name_bundle  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
        err: T.Any = bundle.bundleErrors.head  #118 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #119 (line in Coconut source)
            Problem(  #120 (line in Coconut source)
                i,  #121 (line in Coconut source)
                err.offset,  #122 (line in Coconut source)
                max(err.offset + 1, len(line.rstrip())),  #123 (line in Coconut source)
                parseErrorTextPretty(err).strip()))  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #127 (line in Coconut source)
            found = _coconut.unmatched  #127 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #127 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #127 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_1[0]  #127 (line in Coconut source)
                _coconut_case_match_check_0 = True  #127 (line in Coconut source)
        if _coconut_case_match_check_0:  #127 (line in Coconut source)
            found = _coconut_match_set_name_found  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Statement(i, *found))  #128 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #116 (line in Coconut source)
                _coconut.match_already_handled()  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #116 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_line)  #115 (line in Coconut source)


def good(source: str) -> _coconut.typing.Sequence[Statement]:  #131 (line in Coconut source)
    """The lines that have nothing wrong with them."""  #132 (line in Coconut source)
    return [found.x for found in statements(source) if (isinstance)(found, Right)]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(good)  #131 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    def free(e: Expr) -> T.FrozenSet[str]:  #136 (line in Coconut source)
        """The names that an expression needs."""  #136 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #136 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Lit, 1)[0] or Lit) or _coconut.isinstance(e, _coconut.unhandled_data_type(Var, 1)[0] or Var) or _coconut.isinstance(e, _coconut.unhandled_data_type(Lam, 2)[0] or Lam) or _coconut.isinstance(e, _coconut.unhandled_data_type(App, 2)[0] or App) or _coconut.isinstance(e, _coconut.unhandled_data_type(Op, 3)[0] or Op) or _coconut.isinstance(e, _coconut.unhandled_data_type(If, 3)[0] or If) or _coconut.isinstance(e, _coconut.unhandled_data_type(Let, 3)[0] or Let):  #136 (line in Coconut source)
                pass  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(e)  #136 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Var, 'Var', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Lam, 'Lam', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Let, 'Let', 3)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        if _coconut.isinstance(e, Lit):  #139 (line in Coconut source)
            return _coconut.frozenset()  #139 (line in Coconut source)
        if _coconut.isinstance(e, Var):  #140 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Var)(e))[0]  #140 (line in Coconut source)
            return _coconut.frozenset([_coconut_case_name_0])  #140 (line in Coconut source)
        if _coconut.isinstance(e, Lam):  #141 (line in Coconut source)
            param = _coconut.data_fields_tuple(_coconut.fields_of(Lam)(e))[0]  #141 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(Lam)(e))[1]  #141 (line in Coconut source)
            return free(_coconut_case_body_0) - {param}  #141 (line in Coconut source)
        if _coconut.isinstance(e, App):  #142 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #142 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #142 (line in Coconut source)
            return free(f) | free(x)  #142 (line in Coconut source)
        if _coconut.isinstance(e, Op):  #143 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[1]  #143 (line in Coconut source)
            right = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[2]  #143 (line in Coconut source)
            return free(left) | free(right)  #143 (line in Coconut source)
        if _coconut.isinstance(e, If):  #144 (line in Coconut source)
            cond = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[0]  #144 (line in Coconut source)
            yes = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[1]  #144 (line in Coconut source)
            no = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[2]  #144 (line in Coconut source)
            return free(cond) | free(yes) | free(no)  #144 (line in Coconut source)
        if _coconut.isinstance(e, Let):  #145 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Let)(e))[0]  #145 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Let)(e))[1]  #145 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(Let)(e))[2]  #145 (line in Coconut source)
            return free(value) | (free(_coconut_case_body_1) - {_coconut_case_name_1})  #145 (line in Coconut source)


        # What to say about it


        raise _coconut.NotImplementedError  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'T.FrozenSet[str]'})  #136 (line in Coconut source)
    def free(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """The names that an expression needs."""  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit)):  #139 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #139 (line in Coconut source)
                        _coconut_match_check_0 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Lit, 'Lit', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)

                return _coconut.frozenset()  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #140 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Var, 'Var', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #140 (line in Coconut source)
                        _coconut_match_check_0 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Var, 'Var', 1, ())  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                name = _coconut_match_set_name_name  #140 (line in Coconut source)

                return _coconut.frozenset([name])  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Lam if TYPE_CHECKING or _coconut_type(Lam) is _coconut_type else _coconut_checkable(Lam)):  #141 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Lam, 'Lam', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_param = _coconut_match_temp_7[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_7[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #141 (line in Coconut source)
                        _coconut_match_check_0 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Lam, 'Lam', 2, ())  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                param = _coconut_match_set_name_param  #141 (line in Coconut source)
                body = _coconut_match_set_name_body  #141 (line in Coconut source)

                return free(body) - {param}  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #142 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, App, 'App', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_9[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, App, 'App', 2, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                f = _coconut_match_set_name_f  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)

                return free(f) | free(x)  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #143 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Op, 'Op', 3)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_11[1]  #143 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_11[2]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #143 (line in Coconut source)
                        _coconut_match_check_0 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Op, 'Op', 3, ())  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                left = _coconut_match_set_name_left  #143 (line in Coconut source)
                right = _coconut_match_set_name_right  #143 (line in Coconut source)

                return free(left) | free(right)  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, If if TYPE_CHECKING or _coconut_type(If) is _coconut_type else _coconut_checkable(If)):  #144 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, If, 'If', 3)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_13[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_13[1]  #144 (line in Coconut source)
                        _coconut_match_set_name_no = _coconut_match_temp_13[2]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #144 (line in Coconut source)
                        _coconut_match_check_0 = None  #144 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, If, 'If', 3, ())  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #144 (line in Coconut source)
                yes = _coconut_match_set_name_yes  #144 (line in Coconut source)
                no = _coconut_match_set_name_no  #144 (line in Coconut source)

                return free(cond) | free(yes) | free(no)  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Let if TYPE_CHECKING or _coconut_type(Let) is _coconut_type else _coconut_checkable(Let)):  #145 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Let, 'Let', 3)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_15[1]  #145 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_15[2]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #145 (line in Coconut source)
                        _coconut_match_check_0 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Let, 'Let', 3, ())  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                name = _coconut_match_set_name_name  #145 (line in Coconut source)
                value = _coconut_match_set_name_value  #145 (line in Coconut source)
                body = _coconut_match_set_name_body  #145 (line in Coconut source)

                return free(value) | (free(body) - {name})  #145 (line in Coconut source)






        if not _coconut_match_check_0:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def free', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #136 (line in Coconut source)




def problems(source: str) -> _coconut.typing.Sequence[Problem]:  #151 (line in Coconut source)
    """Lines that can't be read, and names that no line above defines."""  #152 (line in Coconut source)
    return [  #153 (line in Coconut source)
        *(found.x for found in statements(source) if (isinstance)(found, Left)), *(  #154 (line in Coconut source)
            Problem(s.line, *place, f"no variable {name}")  #156 (line in Coconut source)
            for s in good(source)  #157 (line in Coconut source)
            for name in sorted(free(s.expr) - names_above(source, s.line))  #158 (line in Coconut source)
            for place in places(source.splitlines()[s.line], name))]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(problems)  #151 (line in Coconut source)


def names_above(source: str, line: int) -> T.FrozenSet[str]:  #164 (line in Coconut source)
    return frozenset((s.name for s in good(source) if s.line < line))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names_above)  #164 (line in Coconut source)


def places(line: str, name: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]:  #168 (line in Coconut source)
    """Where a name is in a line."""  #169 (line in Coconut source)
    return [  #170 (line in Coconut source)
        found.span()  #171 (line in Coconut source)
        for found in re.finditer(r"[^\W\d_]+", line)  #172 (line in Coconut source)
        if found.group() == name]  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(places)  #168 (line in Coconut source)


def name_at(line: str, column: int) -> _coconut.typing.Optional[str]:  #177 (line in Coconut source)
    """The name that's at a place in a line."""  #178 (line in Coconut source)
    return (next)((  #179 (line in Coconut source)
        found.group()  #180 (line in Coconut source)
        for found in re.finditer(r"[^\W\d_]+", line)  #181 (line in Coconut source)
        if found.start() <= column <= found.end())  #182 (line in Coconut source)
        , None)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name_at)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def definition_of(source: str, line: int, name: str) -> _coconut.typing.Optional[Statement]:  #186 (line in Coconut source)
    """The last line above another that defines a name."""  #187 (line in Coconut source)
    return _coconut_tail_call_of((last))([s for s in good(source) if s.line < line and s.name == name])  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definition_of)  #186 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #191 (line in Coconut source)

def last(xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> _coconut.typing.Optional[_coconut_typevar_A_0]:  #191 (line in Coconut source)
    return xs[-1] if xs else None  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #191 (line in Coconut source)


def value_on(source: str, line: int) -> _coconut.typing.Optional[str]:  #194 (line in Coconut source)
    """What the prompt would answer for a line, after those above it."""  #195 (line in Coconut source)
    return (  #196 (line in Coconut source)
        reduce(after_line, source.splitlines()[:line + 1], (_coconut_frozendict(), None))[1]  #197 (line in Coconut source)
        if any((s.line == line for s in good(source)))  #198 (line in Coconut source)
        else None)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value_on)  #194 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    Answer = _coconut.TypeAliasType("Answer", '(_coconut.typing.Tuple[Env, _coconut.typing.Optional[str]])')  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    Answer = _coconut_type_alias('Answer', '(_coconut.typing.Tuple[Env, _coconut.typing.Optional[str]])', _coconut.globals())  #203 (line in Coconut source)



@_coconut_tco  #206 (line in Coconut source)
def after_line(answer: Answer, line: str) -> Answer:  #206 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_lambda_0 = (  #211 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #210 (line in Coconut source)
                    {**answer[0], name: value},  #211 (line in Coconut source)
                    f"{name} = {shown(value)}")) for  #212 (line in Coconut source)
                [name, value, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #210 (line in Coconut source)
    else:  #207 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #207 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #207 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #207 (line in Coconut source)
                name = _coconut.unmatched  #207 (line in Coconut source)
                value = _coconut.unmatched  #207 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #207 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value, _))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #207 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 3)):  #207 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value, _))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_16[0]  #207 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_16[1]  #207 (line in Coconut source)
            if _coconut_match_kwargs:  #207 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value, _))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
            name = _coconut_match_set_name_name  #207 (line in Coconut source)
            value = _coconut_match_set_name_value  #207 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #207 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, value, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
            return ({**answer[0], name: value},  #211 (line in Coconut source)
                        f"{name} = {shown(value)}")  #212 (line in Coconut source)

    return _coconut_tail_call_of(either)(  #207 (line in Coconut source)
        lambda message: (answer[0], message), (  #208 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((  #210 (line in Coconut source)
                {**answer[0], name: value},  #211 (line in Coconut source)
                f"{name} = {shown(value)}")) for  #212 (line in Coconut source)
            [name, value, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #210 (line in Coconut source)
        defined(answer[0], line))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_line)  #206 (line in Coconut source)


def shown(value: T.Any) -> str:  #219 (line in Coconut source)
    return ("a function" if (isinstance)(value, Function) else str(value))  #220 (line in Coconut source)


# The server


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def with_document(  #227 (line in Coconut source)
    doc: TextDocumentIdentifier,  #228 (line in Coconut source)
    func: _coconut.typing.Callable[[VirtualFile], T.Any],  #229 (line in Coconut source)
    respond: T.Any=pure  #230 (line in Coconut source)
    ) -> LspM[Unit, T.Any]:  #231 (line in Coconut source)
    """Goes on with what's in a document that the editor has open."""  #232 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getVirtualFile(toNormalizedUri(doc.uri)),  #233 (line in Coconut source)
        (lambda found: respond(Right(None)) if (isinstance)(found, Nothing) else func(found.x)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_document)  #227 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def position(file: VirtualFile, line: int, column: int) -> Position:  #238 (line in Coconut source)
    """A place, in the units that editors count in."""  #239 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(codePointPositionToPosition(file, CodePointPosition(line, column)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #238 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def line_range(file: VirtualFile, line: int) -> Range:  #243 (line in Coconut source)
    return _coconut_tail_call_of(Range)(  #244 (line in Coconut source)
        Position(line, 0),  #245 (line in Coconut source)
        position(file, line, len(file.file_text.splitlines()[line])))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line_range)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def check(note: T.Any) -> LspM[Unit, T.Any]:  #250 (line in Coconut source)
    """Tells the editor what's wrong with a document that it has opened or changed."""  #251 (line in Coconut source)
    _coconut_where_doc_0 = note.params.textDocument  #267 (line in Coconut source)


    return _coconut_tail_call_of(with_document)(  #252 (line in Coconut source)
        _coconut_where_doc_0, lambda file: publishDiagnostics(  #254 (line in Coconut source)
            100,  #255 (line in Coconut source)
            toNormalizedUri(_coconut_where_doc_0.uri),  #256 (line in Coconut source)
            Just(file.lsp_version), {  #257 (line in Coconut source)
                # (also when there's nothing wrong, for what was before may be)
                Just("language"): (),  #260 (line in Coconut source)
                **partitionBySource(  #261 (line in Coconut source)
                    [diagnostic(file, p) for p in problems(file.file_text)])}))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #250 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def diagnostic(file: VirtualFile, p: Problem) -> Diagnostic:  #270 (line in Coconut source)
    _coconut_where_length_0 = len(file.file_text.splitlines()[p.line])  #280 (line in Coconut source)


    return _coconut_tail_call_of(Diagnostic)(  #271 (line in Coconut source)
        Range(  #272 (line in Coconut source)
            position(file, p.line, min(p.start, _coconut_where_length_0)),  #273 (line in Coconut source)
            position(file, p.line, min(p.end, _coconut_where_length_0))),  #274 (line in Coconut source)
        p.text,  #276 (line in Coconut source)
        severity=Just(DiagnosticSeverity.Error),  #277 (line in Coconut source)
        source=Just("language"))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagnostic)  #270 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def hover(request: T.Any, respond: T.Any) -> LspM[Unit, T.Any]:  #284 (line in Coconut source)
    """The value of a line, if it doesn't take forever."""  #285 (line in Coconut source)
    doc, at = request.params.textDocument, request.params.position  #286 (line in Coconut source)
    file = await getVirtualFile(toNormalizedUri(doc.uri))  #287 (line in Coconut source)
    value = await liftIO(  #288 (line in Coconut source)
        in_time(IO(lambda: maybe(None, lambda found: value_on(found.file_text, at.line), file))))  #289 (line in Coconut source)
    return respond(Right(_hover(value)))  #291 (line in Coconut source)



@_coconut_tco  #294 (line in Coconut source)
def in_time(answer: IO[_coconut.typing.Optional[str]]) -> IO[_coconut.typing.Optional[str]]:  #294 (line in Coconut source)
    """An answer, or nothing if it would take more than a second, or too much of the stack."""  #295 (line in Coconut source)
    return _coconut_tail_call_of(try_(timeout(1000000, answer), RecursionError).__fmap__)(_coconut_partial(  #296 (line in Coconut source)
        either, const(None), _coconut_partial(maybe, None, ident)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_time)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _hover(text: _coconut.typing.Optional[str]) -> _coconut.typing.Optional[Hover]:  #301 (line in Coconut source)
    if text is None:  #302 (line in Coconut source)
        return None  #302 (line in Coconut source)
    return _coconut_tail_call_of(Hover)(mkMarkdownCodeBlock("haskell", text))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hover)  #301 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def complete(request: T.Any, respond: T.Any) -> LspM[Unit, T.Any]:  #305 (line in Coconut source)
    return _coconut_tail_call_of(with_document)(  #306 (line in Coconut source)
        request.params.textDocument,  #307 (line in Coconut source)
        lambda file: respond(  #308 (line in Coconut source)
            Right([  #309 (line in Coconut source)
                    CompletionItem(name, kind=Just(kind))  #311 (line in Coconut source)
                    for kind, names in [(  #312 (line in Coconut source)
                            CompletionItemKind.Variable,  #314 (line in Coconut source)
                            names_above(file.file_text, request.params.position.line)),  #315 (line in Coconut source)
                        (CompletionItemKind.Keyword, keywords)]  #317 (line in Coconut source)
                    for name in sorted(names)])),  #319 (line in Coconut source)
        respond)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #305 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def go_to_definition(request: T.Any, respond: T.Any) -> LspM[Unit, T.Any]:  #327 (line in Coconut source)
    return _coconut_tail_call_of(with_document)(  #328 (line in Coconut source)
        request.params.textDocument,  #329 (line in Coconut source)
        lambda file: respond(Right(_defined_at(file, request.params))),  #330 (line in Coconut source)
        respond)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_to_definition)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def _defined_at(file: VirtualFile, params: T.Any) -> _coconut.typing.Optional[Location]:  #335 (line in Coconut source)
    lines = file.file_text.splitlines()  #336 (line in Coconut source)
    place = positionToCodePointPosition(file, params.position)  #337 (line in Coconut source)
    if (isinstance)(place, Nothing) or place.x.line >= len(lines):  #338 (line in Coconut source)
        return None  #339 (line in Coconut source)
    name = name_at(lines[place.x.line], place.x.character)  #340 (line in Coconut source)
    found = None if name is None else definition_of(file.file_text, place.x.line, name)  #341 (line in Coconut source)
    if found is None:  #342 (line in Coconut source)
        return None  #342 (line in Coconut source)
    return _coconut_tail_call_of(Location)(  #342 (line in Coconut source)
        params.textDocument.uri, line_range(file, found.line))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined_at)  #335 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def symbols(request: T.Any, respond: T.Any) -> LspM[Unit, T.Any]:  #347 (line in Coconut source)
    return _coconut_tail_call_of(with_document)(  #348 (line in Coconut source)
        request.params.textDocument,  #349 (line in Coconut source)
        lambda file: respond(  #350 (line in Coconut source)
            Right([  #351 (line in Coconut source)
                    DocumentSymbol(  #353 (line in Coconut source)
                        s.name,  #354 (line in Coconut source)
                        SymbolKind.Function if (isinstance)(s.expr, Lam) else SymbolKind.Variable,  #355 (line in Coconut source)
                        line_range(file, s.line),  #356 (line in Coconut source)
                        line_range(file, s.line))  #357 (line in Coconut source)
                    for s in good(file.file_text)  #359 (line in Coconut source)
                    if s.name != "it"])),  #360 (line in Coconut source)
        respond)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols)  #347 (line in Coconut source)


handlers: Handlers = mconcat([  #368 (line in Coconut source)
        notificationHandler(SMethod_TextDocumentDidOpen, check),  #370 (line in Coconut source)
        notificationHandler(SMethod_TextDocumentDidChange, check),  #371 (line in Coconut source)
        notificationHandler(SMethod_TextDocumentDidClose, lambda _note: pure(())),  #372 (line in Coconut source)
        requestHandler(SMethod_TextDocumentHover, hover),  #373 (line in Coconut source)
        requestHandler(SMethod_TextDocumentCompletion, complete),  #374 (line in Coconut source)
        requestHandler(SMethod_TextDocumentDefinition, go_to_definition),  #375 (line in Coconut source)
        requestHandler(SMethod_TextDocumentDocumentSymbol, symbols)])  #376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)

server: ServerDefinition[Unit] = ServerDefinition(  #380 (line in Coconut source)
    staticHandlers=const(handlers),  #381 (line in Coconut source)
    defaultConfig=(),  #382 (line in Coconut source)
    configSection="language",  #383 (line in Coconut source)
    parseConfig=lambda _old, _v: Right(()),  #384 (line in Coconut source)
    options=defaultOptions._replace(  #385 (line in Coconut source)
        optTextDocumentSync=Just(  #386 (line in Coconut source)
            TextDocumentSyncOptions(  #387 (line in Coconut source)
                openClose=Just(True), change=Just(TextDocumentSyncKind.Incremental)))))  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #380 (line in Coconut source)


if __name__ == "__main__":  #395 (line in Coconut source)
    sys.exit(unIO(runServer(server)))  #396 (line in Coconut source)
