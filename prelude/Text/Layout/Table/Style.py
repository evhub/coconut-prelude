#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a89a977

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Layout/Table/Style.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Style (the table-layout package): how a table's borders and
separators are drawn.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.Text.Layout.Table.LineStyle import DoubleLine  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import HeavyLine  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import LineStyle  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import NoLine  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import SingleLine  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import asciiHorizontal  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import asciiJoinString4  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import asciiVertical  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import makeLineBold  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import roundedAsciiJoinString4  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import unicodeHorizontal  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import unicodeJoinString4  #6 (line in Coconut source)
from prelude.Text.Layout.Table.LineStyle import unicodeVertical  #6 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_TableStyle(_coconut.typing.Tuple['str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_C_0], str]', 'str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_C_0], str]', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_C_0], str]', 'str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], str]', 'str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_R_0], str]', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_R_0], str]', 'str', 'str', 'str', 'str', 'str', 'str', 'str', 'str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_C_0], str]', '_coconut.typing.Callable[[_coconut_typevar_R_0], str]', '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_C_0], str]', '_coconut.typing.Callable[[_coconut_typevar_R_0], str]', '_coconut.typing.Callable[[_coconut_typevar_R_0], str]', '_coconut.typing.Callable[[_coconut_typevar_C_0], str]', 'str', 'str', 'str', '_coconut.typing.Callable[[_coconut_typevar_C_0], str]', 'str', 'str', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0]):  #23 (line in Coconut source)
        __match_args__ = ('headerSepH', 'headerSepLC', 'headerSepRC', 'headerSepC', 'headerTopH', 'headerTopL', 'headerTopR', 'headerTopC', 'headerL', 'headerR', 'headerC', 'rowHeaderSepV', 'rowHeaderSepTC', 'rowHeaderSepBC', 'rowHeaderSepC', 'rowHeaderLeftV', 'rowHeaderLeftT', 'rowHeaderLeftB', 'rowHeaderLeftC', 'rowHeaderT', 'rowHeaderB', 'rowHeaderC', 'bothHeadersTL', 'bothHeadersTR', 'bothHeadersBL', 'bothHeadersBR', 'bothHeadersL', 'bothHeadersR', 'bothHeadersT', 'bothHeadersB', 'groupL', 'groupR', 'groupC', 'groupSepH', 'groupSepC', 'groupSepLC', 'groupSepRC', 'groupTopC', 'groupTopL', 'groupTopR', 'groupTopH', 'groupBottomC', 'groupBottomL', 'groupBottomR', 'groupBottomH')  #23 (line in Coconut source)
        def __new__(cls,  #23 (line in Coconut source)
            headerSepH: 'str',  #24 (line in Coconut source)
            headerSepLC: 'str',  #25 (line in Coconut source)
            headerSepRC: 'str',  #26 (line in Coconut source)
            headerSepC: '_coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_C_0], str]',  #27 (line in Coconut source)
            headerTopH: 'str',  #28 (line in Coconut source)
            headerTopL: 'str',  #29 (line in Coconut source)
            headerTopR: 'str',  #30 (line in Coconut source)
            headerTopC: '_coconut.typing.Callable[[_coconut_typevar_C_0], str]',  #31 (line in Coconut source)
            headerL: 'str',  #32 (line in Coconut source)
            headerR: 'str',  #33 (line in Coconut source)
            headerC: '_coconut.typing.Callable[[_coconut_typevar_C_0], str]',  #34 (line in Coconut source)
            rowHeaderSepV: 'str',  #35 (line in Coconut source)
            rowHeaderSepTC: 'str',  #36 (line in Coconut source)
            rowHeaderSepBC: 'str',  #37 (line in Coconut source)
            rowHeaderSepC: '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], str]',  #38 (line in Coconut source)
            rowHeaderLeftV: 'str',  #39 (line in Coconut source)
            rowHeaderLeftT: 'str',  #40 (line in Coconut source)
            rowHeaderLeftB: 'str',  #41 (line in Coconut source)
            rowHeaderLeftC: '_coconut.typing.Callable[[_coconut_typevar_R_0], str]',  #42 (line in Coconut source)
            rowHeaderT: 'str',  #43 (line in Coconut source)
            rowHeaderB: 'str',  #44 (line in Coconut source)
            rowHeaderC: '_coconut.typing.Callable[[_coconut_typevar_R_0], str]',  #45 (line in Coconut source)
            bothHeadersTL: 'str',  #46 (line in Coconut source)
            bothHeadersTR: 'str',  #47 (line in Coconut source)
            bothHeadersBL: 'str',  #48 (line in Coconut source)
            bothHeadersBR: 'str',  #49 (line in Coconut source)
            bothHeadersL: 'str',  #50 (line in Coconut source)
            bothHeadersR: 'str',  #51 (line in Coconut source)
            bothHeadersT: 'str',  #52 (line in Coconut source)
            bothHeadersB: 'str',  #53 (line in Coconut source)
            groupL: 'str',  #54 (line in Coconut source)
            groupR: 'str',  #55 (line in Coconut source)
            groupC: '_coconut.typing.Callable[[_coconut_typevar_C_0], str]',  #56 (line in Coconut source)
            groupSepH: '_coconut.typing.Callable[[_coconut_typevar_R_0], str]',  #57 (line in Coconut source)
            groupSepC: '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_C_0], str]',  #58 (line in Coconut source)
            groupSepLC: '_coconut.typing.Callable[[_coconut_typevar_R_0], str]',  #59 (line in Coconut source)
            groupSepRC: '_coconut.typing.Callable[[_coconut_typevar_R_0], str]',  #60 (line in Coconut source)
            groupTopC: '_coconut.typing.Callable[[_coconut_typevar_C_0], str]',  #61 (line in Coconut source)
            groupTopL: 'str',  #62 (line in Coconut source)
            groupTopR: 'str',  #63 (line in Coconut source)
            groupTopH: 'str',  #64 (line in Coconut source)
            groupBottomC: '_coconut.typing.Callable[[_coconut_typevar_C_0], str]',  #65 (line in Coconut source)
            groupBottomL: 'str',  #66 (line in Coconut source)
            groupBottomR: 'str',  #67 (line in Coconut source)
            groupBottomH: 'str'):  #68 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerSepH(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerSepLC(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerSepRC(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerSepC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerTopH(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerTopL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerTopR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerTopC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def headerC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderSepV(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderSepTC(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderSepBC(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderSepC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderLeftV(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderLeftT(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderLeftB(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderLeftC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderT(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderB(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rowHeaderC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersTL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersTR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersBL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersBR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersT(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def bothHeadersB(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupSepH(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupSepC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupSepLC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupSepRC(self) -> '_coconut.typing.Callable[[_coconut_typevar_R_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupTopC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupTopL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupTopR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupTopH(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupBottomC(self) -> '_coconut.typing.Callable[[_coconut_typevar_C_0], str]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupBottomL(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupBottomR(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def groupBottomH(self) -> 'str':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_TableStyle(_coconut.NamedTuple("TableStyle", [("headerSepH", 'str'), ("headerSepLC", 'str'), ("headerSepRC", 'str'), ("headerSepC", '_coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_C_0], str]'), ("headerTopH", 'str'), ("headerTopL", 'str'), ("headerTopR", 'str'), ("headerTopC", '_coconut.typing.Callable[[_coconut_typevar_C_0], str]'), ("headerL", 'str'), ("headerR", 'str'), ("headerC", '_coconut.typing.Callable[[_coconut_typevar_C_0], str]'), ("rowHeaderSepV", 'str'), ("rowHeaderSepTC", 'str'), ("rowHeaderSepBC", 'str'), ("rowHeaderSepC", '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], str]'), ("rowHeaderLeftV", 'str'), ("rowHeaderLeftT", 'str'), ("rowHeaderLeftB", 'str'), ("rowHeaderLeftC", '_coconut.typing.Callable[[_coconut_typevar_R_0], str]'), ("rowHeaderT", 'str'), ("rowHeaderB", 'str'), ("rowHeaderC", '_coconut.typing.Callable[[_coconut_typevar_R_0], str]'), ("bothHeadersTL", 'str'), ("bothHeadersTR", 'str'), ("bothHeadersBL", 'str'), ("bothHeadersBR", 'str'), ("bothHeadersL", 'str'), ("bothHeadersR", 'str'), ("bothHeadersT", 'str'), ("bothHeadersB", 'str'), ("groupL", 'str'), ("groupR", 'str'), ("groupC", '_coconut.typing.Callable[[_coconut_typevar_C_0], str]'), ("groupSepH", '_coconut.typing.Callable[[_coconut_typevar_R_0], str]'), ("groupSepC", '_coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_C_0], str]'), ("groupSepLC", '_coconut.typing.Callable[[_coconut_typevar_R_0], str]'), ("groupSepRC", '_coconut.typing.Callable[[_coconut_typevar_R_0], str]'), ("groupTopC", '_coconut.typing.Callable[[_coconut_typevar_C_0], str]'), ("groupTopL", 'str'), ("groupTopR", 'str'), ("groupTopH", 'str'), ("groupBottomC", '_coconut.typing.Callable[[_coconut_typevar_C_0], str]'), ("groupBottomL", 'str'), ("groupBottomR", 'str'), ("groupBottomH", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class TableStyle(_coconut_data_fields_TableStyle[_coconut_typevar_R_0, _coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_C_0]):  #23 (line in Coconut source)
    """
    data TableStyle rowSep colSep
    -- the characters for each part of a table, from a header's separators, for
    --  those that depend on them. H is a horizontal line, V a vertical one,
    --  T, B, L, and R the top, bottom, left, and right, and C where a
    --  separator goes through
    """  #76 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('headerSepH', 'headerSepLC', 'headerSepRC', 'headerSepC', 'headerTopH', 'headerTopL', 'headerTopR', 'headerTopC', 'headerL', 'headerR', 'headerC', 'rowHeaderSepV', 'rowHeaderSepTC', 'rowHeaderSepBC', 'rowHeaderSepC', 'rowHeaderLeftV', 'rowHeaderLeftT', 'rowHeaderLeftB', 'rowHeaderLeftC', 'rowHeaderT', 'rowHeaderB', 'rowHeaderC', 'bothHeadersTL', 'bothHeadersTR', 'bothHeadersBL', 'bothHeadersBR', 'bothHeadersL', 'bothHeadersR', 'bothHeadersT', 'bothHeadersB', 'groupL', 'groupR', 'groupC', 'groupSepH', 'groupSepC', 'groupSepLC', 'groupSepRC', 'groupTopC', 'groupTopL', 'groupTopR', 'groupTopH', 'groupBottomC', 'groupBottomL', 'groupBottomR', 'groupBottomH')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        headerSepH: str  #23 (line in Coconut source)
        headerSepLC: str  #23 (line in Coconut source)
        headerSepRC: str  #23 (line in Coconut source)
        headerSepC: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_C_0], str]  #23 (line in Coconut source)
        headerTopH: str  #23 (line in Coconut source)
        headerTopL: str  #23 (line in Coconut source)
        headerTopR: str  #23 (line in Coconut source)
        headerTopC: _coconut.typing.Callable[[_coconut_typevar_C_0], str]  #23 (line in Coconut source)
        headerL: str  #23 (line in Coconut source)
        headerR: str  #23 (line in Coconut source)
        headerC: _coconut.typing.Callable[[_coconut_typevar_C_0], str]  #23 (line in Coconut source)
        rowHeaderSepV: str  #23 (line in Coconut source)
        rowHeaderSepTC: str  #23 (line in Coconut source)
        rowHeaderSepBC: str  #23 (line in Coconut source)
        rowHeaderSepC: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], str]  #23 (line in Coconut source)
        rowHeaderLeftV: str  #23 (line in Coconut source)
        rowHeaderLeftT: str  #23 (line in Coconut source)
        rowHeaderLeftB: str  #23 (line in Coconut source)
        rowHeaderLeftC: _coconut.typing.Callable[[_coconut_typevar_R_0], str]  #23 (line in Coconut source)
        rowHeaderT: str  #23 (line in Coconut source)
        rowHeaderB: str  #23 (line in Coconut source)
        rowHeaderC: _coconut.typing.Callable[[_coconut_typevar_R_0], str]  #23 (line in Coconut source)
        bothHeadersTL: str  #23 (line in Coconut source)
        bothHeadersTR: str  #23 (line in Coconut source)
        bothHeadersBL: str  #23 (line in Coconut source)
        bothHeadersBR: str  #23 (line in Coconut source)
        bothHeadersL: str  #23 (line in Coconut source)
        bothHeadersR: str  #23 (line in Coconut source)
        bothHeadersT: str  #23 (line in Coconut source)
        bothHeadersB: str  #23 (line in Coconut source)
        groupL: str  #23 (line in Coconut source)
        groupR: str  #23 (line in Coconut source)
        groupC: _coconut.typing.Callable[[_coconut_typevar_C_0], str]  #23 (line in Coconut source)
        groupSepH: _coconut.typing.Callable[[_coconut_typevar_R_0], str]  #23 (line in Coconut source)
        groupSepC: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_C_0], str]  #23 (line in Coconut source)
        groupSepLC: _coconut.typing.Callable[[_coconut_typevar_R_0], str]  #23 (line in Coconut source)
        groupSepRC: _coconut.typing.Callable[[_coconut_typevar_R_0], str]  #23 (line in Coconut source)
        groupTopC: _coconut.typing.Callable[[_coconut_typevar_C_0], str]  #23 (line in Coconut source)
        groupTopL: str  #23 (line in Coconut source)
        groupTopR: str  #23 (line in Coconut source)
        groupTopH: str  #23 (line in Coconut source)
        groupBottomC: _coconut.typing.Callable[[_coconut_typevar_C_0], str]  #23 (line in Coconut source)
        groupBottomL: str  #23 (line in Coconut source)
        groupBottomR: str  #23 (line in Coconut source)
        groupBottomH: str  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headerSepH, headerSepLC, headerSepRC, headerSepC, headerTopH, headerTopL, headerTopR, headerTopC, headerL, headerR, headerC, rowHeaderSepV, rowHeaderSepTC, rowHeaderSepBC, rowHeaderSepC, rowHeaderLeftV, rowHeaderLeftT, rowHeaderLeftB, rowHeaderLeftC, rowHeaderT, rowHeaderB, rowHeaderC, bothHeadersTL, bothHeadersTR, bothHeadersBL, bothHeadersBR, bothHeadersL, bothHeadersR, bothHeadersT, bothHeadersB, groupL, groupR, groupC, groupSepH, groupSepC, groupSepLC, groupSepRC, groupTopC, groupTopL, groupTopR, groupTopH, groupBottomC, groupBottomL, groupBottomR, groupBottomH,) = _coconut.data_field_getters(45)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headerSepH', 'headerSepLC', 'headerSepRC', 'headerSepC', 'headerTopH', 'headerTopL', 'headerTopR', 'headerTopC', 'headerL', 'headerR', 'headerC', 'rowHeaderSepV', 'rowHeaderSepTC', 'rowHeaderSepBC', 'rowHeaderSepC', 'rowHeaderLeftV', 'rowHeaderLeftT', 'rowHeaderLeftB', 'rowHeaderLeftC', 'rowHeaderT', 'rowHeaderB', 'rowHeaderC', 'bothHeadersTL', 'bothHeadersTR', 'bothHeadersBL', 'bothHeadersBR', 'bothHeadersL', 'bothHeadersR', 'bothHeadersT', 'bothHeadersB', 'groupL', 'groupR', 'groupC', 'groupSepH', 'groupSepC', 'groupSepLC', 'groupSepRC', 'groupTopC', 'groupTopL', 'groupTopR', 'groupTopH', 'groupBottomC', 'groupBottomL', 'groupBottomR', 'groupBottomH'))  #23 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def inheritStyle(  #79 (line in Coconut source)
    row: _coconut.typing.Callable[[_coconut_typevar_R_1], _coconut_typevar_A_0],  #80 (line in Coconut source)
    col: _coconut.typing.Callable[[_coconut_typevar_C_1], _coconut_typevar_B_0],  #81 (line in Coconut source)
    style: TableStyle[_coconut_typevar_A_0, _coconut_typevar_B_0]  #82 (line in Coconut source)
    ) -> TableStyle[_coconut_typevar_R_1, _coconut_typevar_C_1]:  #83 (line in Coconut source)
    """
    inheritStyle :: (c -> a) -> (d -> b) -> TableStyle a b -> TableStyle c d
    -- a style for other kinds of separators, given what they are in this one
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(inheritStyleHeaderGroup)(row, row, col, col, style)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inheritStyle)  #79 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def inheritStyleHeaderGroup(  #91 (line in Coconut source)
    rowHead: _coconut.typing.Callable[[_coconut_typevar_R_2], _coconut_typevar_A_1],  #92 (line in Coconut source)
    row: _coconut.typing.Callable[[_coconut_typevar_R_2], _coconut_typevar_A_1],  #93 (line in Coconut source)
    colHead: _coconut.typing.Callable[[_coconut_typevar_C_2], _coconut_typevar_B_1],  #94 (line in Coconut source)
    col: _coconut.typing.Callable[[_coconut_typevar_C_2], _coconut_typevar_B_1],  #95 (line in Coconut source)
    style: TableStyle[_coconut_typevar_A_1, _coconut_typevar_B_1]  #96 (line in Coconut source)
    ) -> TableStyle[_coconut_typevar_R_2, _coconut_typevar_C_2]:  #97 (line in Coconut source)
    """
    inheritStyleHeaderGroup
        :: (c -> a) -> (c -> a) -> (d -> b) -> (d -> b) -> TableStyle a b -> TableStyle c d
    -- inheritStyle, with different lines in the headers
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #103 (line in Coconut source)
        headerSepC=lambda a, b: style.headerSepC(colHead(a), col(b)),  #104 (line in Coconut source)
        headerTopC=_coconut_base_compose(colHead, (style.headerTopC, 0, False)),  #105 (line in Coconut source)
        headerC=_coconut_base_compose(colHead, (style.headerC, 0, False)),  #106 (line in Coconut source)
        rowHeaderSepC=lambda a, b: style.rowHeaderSepC(rowHead(a), row(b)),  #107 (line in Coconut source)
        rowHeaderLeftC=_coconut_base_compose(rowHead, (style.rowHeaderLeftC, 0, False)),  #108 (line in Coconut source)
        rowHeaderC=_coconut_base_compose(rowHead, (style.rowHeaderC, 0, False)),  #109 (line in Coconut source)
        groupC=_coconut_base_compose(col, (style.groupC, 0, False)),  #110 (line in Coconut source)
        groupSepH=_coconut_base_compose(row, (style.groupSepH, 0, False)),  #111 (line in Coconut source)
        groupSepC=lambda a, b: style.groupSepC(row(a), col(b)),  #112 (line in Coconut source)
        groupSepLC=_coconut_base_compose(row, (style.groupSepLC, 0, False)),  #113 (line in Coconut source)
        groupSepRC=_coconut_base_compose(row, (style.groupSepRC, 0, False)),  #114 (line in Coconut source)
        groupTopC=_coconut_base_compose(col, (style.groupTopC, 0, False)),  #115 (line in Coconut source)
        groupBottomC=_coconut_base_compose(col, (style.groupBottomC, 0, False)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inheritStyleHeaderGroup)  #91 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def withoutBorders(style: TableStyle[_coconut_typevar_R_3, _coconut_typevar_C_3]) -> TableStyle[_coconut_typevar_R_3, _coconut_typevar_C_3]:  #120 (line in Coconut source)
    """
    withoutBorders :: TableStyle a b -> TableStyle a b
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((withoutTopBorder))(  #124 (line in Coconut source)
        (withoutBottomBorder)(  #128 (line in Coconut source)
        (withoutLeftBorder)(  #127 (line in Coconut source)
        (withoutRightBorder)(style))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutBorders)  #120 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def withoutTopBorder(style: TableStyle[_coconut_typevar_R_4, _coconut_typevar_C_4]) -> TableStyle[_coconut_typevar_R_4, _coconut_typevar_C_4]:  #133 (line in Coconut source)
    """
    withoutTopBorder :: TableStyle a b -> TableStyle a b
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #137 (line in Coconut source)
        headerTopH="",  #138 (line in Coconut source)
        headerTopL="",  #139 (line in Coconut source)
        headerTopR="",  #140 (line in Coconut source)
        rowHeaderLeftT="",  #141 (line in Coconut source)
        rowHeaderT="",  #142 (line in Coconut source)
        rowHeaderSepTC="",  #143 (line in Coconut source)
        bothHeadersTL="",  #144 (line in Coconut source)
        bothHeadersTR="",  #145 (line in Coconut source)
        bothHeadersT="",  #146 (line in Coconut source)
        groupTopL="",  #147 (line in Coconut source)
        groupTopR="",  #148 (line in Coconut source)
        groupTopH="",  #149 (line in Coconut source)
        headerTopC=const(""),  #150 (line in Coconut source)
        groupTopC=const(""))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutTopBorder)  #133 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #155 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def withoutBottomBorder(style: TableStyle[_coconut_typevar_R_5, _coconut_typevar_C_5]) -> TableStyle[_coconut_typevar_R_5, _coconut_typevar_C_5]:  #155 (line in Coconut source)
    """
    withoutBottomBorder :: TableStyle a b -> TableStyle a b
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #159 (line in Coconut source)
        rowHeaderLeftB="",  #160 (line in Coconut source)
        rowHeaderB="",  #161 (line in Coconut source)
        rowHeaderSepBC="",  #162 (line in Coconut source)
        groupBottomL="",  #163 (line in Coconut source)
        groupBottomR="",  #164 (line in Coconut source)
        groupBottomH="",  #165 (line in Coconut source)
        groupBottomC=const(""))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutBottomBorder)  #155 (line in Coconut source)


_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #170 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def withoutLeftBorder(style: TableStyle[_coconut_typevar_R_6, _coconut_typevar_C_6]) -> TableStyle[_coconut_typevar_R_6, _coconut_typevar_C_6]:  #170 (line in Coconut source)
    """
    withoutLeftBorder :: TableStyle a b -> TableStyle a b
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #174 (line in Coconut source)
        headerSepLC="",  #175 (line in Coconut source)
        headerTopL="",  #176 (line in Coconut source)
        headerL="",  #177 (line in Coconut source)
        rowHeaderLeftV="",  #178 (line in Coconut source)
        rowHeaderLeftT="",  #179 (line in Coconut source)
        rowHeaderLeftB="",  #180 (line in Coconut source)
        bothHeadersTL="",  #181 (line in Coconut source)
        bothHeadersBL="",  #182 (line in Coconut source)
        bothHeadersL="",  #183 (line in Coconut source)
        groupL="",  #184 (line in Coconut source)
        groupTopL="",  #185 (line in Coconut source)
        groupBottomL="",  #186 (line in Coconut source)
        rowHeaderLeftC=const(""),  #187 (line in Coconut source)
        groupSepLC=const(""))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutLeftBorder)  #170 (line in Coconut source)


_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def withoutRightBorder(style: TableStyle[_coconut_typevar_R_7, _coconut_typevar_C_7]) -> TableStyle[_coconut_typevar_R_7, _coconut_typevar_C_7]:  #192 (line in Coconut source)
    """
    withoutRightBorder :: TableStyle a b -> TableStyle a b
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #196 (line in Coconut source)
        headerSepRC="",  #197 (line in Coconut source)
        headerTopR="",  #198 (line in Coconut source)
        headerR="",  #199 (line in Coconut source)
        groupR="",  #200 (line in Coconut source)
        groupTopR="",  #201 (line in Coconut source)
        groupBottomR="",  #202 (line in Coconut source)
        groupSepRC=const(""))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutRightBorder)  #192 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def withRoundCorners(style: TableStyle[_coconut_typevar_R_8, _coconut_typevar_C_8]) -> TableStyle[_coconut_typevar_R_8, _coconut_typevar_C_8]:  #207 (line in Coconut source)
    """
    withRoundCorners :: TableStyle a b -> TableStyle a b
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(style._replace)(  #211 (line in Coconut source)
        headerTopL="╭",  #212 (line in Coconut source)
        rowHeaderLeftT="╭",  #213 (line in Coconut source)
        bothHeadersTL="╭",  #214 (line in Coconut source)
        groupTopL="╭",  #215 (line in Coconut source)
        headerTopR="╮",  #216 (line in Coconut source)
        groupTopR="╮",  #217 (line in Coconut source)
        rowHeaderLeftB="╰",  #218 (line in Coconut source)
        groupBottomL="╰",  #219 (line in Coconut source)
        groupBottomR="╯")  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRoundCorners)  #207 (line in Coconut source)


class TableStyleSpec(_coconut.NamedTuple("TableStyleSpec", [("headerSep", 'LineStyle'), ("headerTop", 'LineStyle'), ("headerLeft", 'LineStyle'), ("headerRight", 'LineStyle'), ("rowHeaderSep", 'LineStyle'), ("rowHeaderLeft", 'LineStyle'), ("rowHeaderTop", 'LineStyle'), ("rowHeaderBottom", 'LineStyle'), ("bothHeadersTop", 'LineStyle'), ("bothHeadersBottom", 'LineStyle'), ("bothHeadersLeft", 'LineStyle'), ("bothHeadersRight", 'LineStyle'), ("groupLeft", 'LineStyle'), ("groupRight", 'LineStyle'), ("groupTop", 'LineStyle'), ("groupBottom", 'LineStyle')])):  #224 (line in Coconut source)
    """
    data TableStyleSpec
    -- the kind of line for each part of a table
    """  #245 (line in Coconut source)


    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('headerSep', 'headerTop', 'headerLeft', 'headerRight', 'rowHeaderSep', 'rowHeaderLeft', 'rowHeaderTop', 'rowHeaderBottom', 'bothHeadersTop', 'bothHeadersBottom', 'bothHeadersLeft', 'bothHeadersRight', 'groupLeft', 'groupRight', 'groupTop', 'groupBottom')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        headerSep: LineStyle  #224 (line in Coconut source)
        headerTop: LineStyle  #224 (line in Coconut source)
        headerLeft: LineStyle  #224 (line in Coconut source)
        headerRight: LineStyle  #224 (line in Coconut source)
        rowHeaderSep: LineStyle  #224 (line in Coconut source)
        rowHeaderLeft: LineStyle  #224 (line in Coconut source)
        rowHeaderTop: LineStyle  #224 (line in Coconut source)
        rowHeaderBottom: LineStyle  #224 (line in Coconut source)
        bothHeadersTop: LineStyle  #224 (line in Coconut source)
        bothHeadersBottom: LineStyle  #224 (line in Coconut source)
        bothHeadersLeft: LineStyle  #224 (line in Coconut source)
        bothHeadersRight: LineStyle  #224 (line in Coconut source)
        groupLeft: LineStyle  #224 (line in Coconut source)
        groupRight: LineStyle  #224 (line in Coconut source)
        groupTop: LineStyle  #224 (line in Coconut source)
        groupBottom: LineStyle  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headerSep, headerTop, headerLeft, headerRight, rowHeaderSep, rowHeaderLeft, rowHeaderTop, rowHeaderBottom, bothHeadersTop, bothHeadersBottom, bothHeadersLeft, bothHeadersRight, groupLeft, groupRight, groupTop, groupBottom,) = _coconut.data_field_getters(16)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headerSep', 'headerTop', 'headerLeft', 'headerRight', 'rowHeaderSep', 'rowHeaderLeft', 'rowHeaderTop', 'rowHeaderBottom', 'bothHeadersTop', 'bothHeadersBottom', 'bothHeadersLeft', 'bothHeadersRight', 'groupLeft', 'groupRight', 'groupTop', 'groupBottom'))  #224 (line in Coconut source)

def simpleTableStyleSpec(headers: LineStyle, groups: LineStyle) -> TableStyleSpec:  #248 (line in Coconut source)
    """
    simpleTableStyleSpec :: LineStyle -> LineStyle -> TableStyleSpec
    -- one kind of line for the headers and another for the rest
    """  #252 (line in Coconut source)
    return TableStyleSpec(*[headers,] * 12, *[groups,] * 4)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleTableStyleSpec)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def setTableStyleSpecSeparator(line: LineStyle, spec: TableStyleSpec) -> TableStyleSpec:  #256 (line in Coconut source)
    """
    setTableStyleSpecSeparator :: LineStyle -> TableStyleSpec -> TableStyleSpec
    -- the line between the headers and the rest
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(spec._replace)(  #261 (line in Coconut source)
        headerSep=line, rowHeaderSep=line, bothHeadersBottom=line, bothHeadersRight=line)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTableStyleSpecSeparator)  #256 (line in Coconut source)


def tableStyleFromSpec(  #266 (line in Coconut source)
    across: _coconut.typing.Callable[[LineStyle], str],  #267 (line in Coconut source)
    down: _coconut.typing.Callable[[LineStyle], str],  #268 (line in Coconut source)
    join: _coconut.typing.Callable[[LineStyle, LineStyle, LineStyle, LineStyle], str],  #269 (line in Coconut source)
    spec: TableStyleSpec  #270 (line in Coconut source)
    ) -> TableStyle[LineStyle, LineStyle]:  #271 (line in Coconut source)
    """
    tableStyleFromSpec
        :: (LineStyle -> String)
        -> (LineStyle -> String)
        -> (LineStyle -> LineStyle -> LineStyle -> LineStyle -> String)
        -> TableStyleSpec
        -> TableStyle LineStyle LineStyle
    """  #279 (line in Coconut source)
    return TableStyle(  #280 (line in Coconut source)
        headerSepH=across(spec.headerSep),  #281 (line in Coconut source)
        headerSepLC=join(NoLine(), spec.headerSep, spec.headerLeft, spec.groupLeft),  #282 (line in Coconut source)
        headerSepRC=join(spec.headerSep, NoLine(), spec.headerRight, spec.groupRight),  #283 (line in Coconut source)
        headerSepC=_coconut_partial(join, spec.headerSep, spec.headerSep),  #284 (line in Coconut source)
        headerTopH=across(spec.headerTop),  #285 (line in Coconut source)
        headerTopL=join(NoLine(), spec.headerTop, NoLine(), spec.headerLeft),  #286 (line in Coconut source)
        headerTopR=join(spec.headerTop, NoLine(), NoLine(), spec.headerRight),  #287 (line in Coconut source)
        headerTopC=_coconut_partial(join, spec.headerTop, spec.headerTop, NoLine()),  #288 (line in Coconut source)
        headerL=down(spec.headerLeft),  #289 (line in Coconut source)
        headerR=down(spec.headerRight),  #290 (line in Coconut source)
        headerC=down,  #291 (line in Coconut source)
        rowHeaderSepV=down(spec.rowHeaderSep),  #292 (line in Coconut source)
        rowHeaderSepTC=join(  #293 (line in Coconut source)
            spec.rowHeaderTop, spec.groupTop, NoLine(), spec.rowHeaderSep),  #294 (line in Coconut source)
        rowHeaderSepBC=join(  #296 (line in Coconut source)
            spec.rowHeaderBottom, spec.groupBottom, spec.rowHeaderSep, NoLine()),  #297 (line in Coconut source)
        rowHeaderSepC=lambda h, g: join(h, g, spec.rowHeaderSep, spec.rowHeaderSep),  #299 (line in Coconut source)
        rowHeaderLeftV=down(spec.rowHeaderLeft),  #300 (line in Coconut source)
        rowHeaderLeftT=join(NoLine(), spec.rowHeaderTop, NoLine(), spec.rowHeaderLeft),  #301 (line in Coconut source)
        rowHeaderLeftB=join(  #302 (line in Coconut source)
            NoLine(), spec.rowHeaderBottom, spec.rowHeaderLeft, NoLine()),  #303 (line in Coconut source)
        rowHeaderLeftC=lambda h: join(NoLine(), h, spec.rowHeaderLeft, spec.rowHeaderLeft),  #305 (line in Coconut source)
        rowHeaderT=across(spec.rowHeaderTop),  #306 (line in Coconut source)
        rowHeaderB=across(spec.rowHeaderBottom),  #307 (line in Coconut source)
        rowHeaderC=across,  #308 (line in Coconut source)
        bothHeadersTL=join(  #309 (line in Coconut source)
            NoLine(), spec.bothHeadersTop, NoLine(), spec.bothHeadersLeft),  #310 (line in Coconut source)
        bothHeadersTR=join(  #312 (line in Coconut source)
            spec.bothHeadersTop, spec.headerTop, NoLine(), spec.bothHeadersRight),  #313 (line in Coconut source)
        bothHeadersBL=join(  #315 (line in Coconut source)
            NoLine(), spec.bothHeadersBottom, spec.bothHeadersLeft, spec.rowHeaderLeft),  #316 (line in Coconut source)
        bothHeadersBR=join(  #318 (line in Coconut source)
            spec.bothHeadersBottom,  #319 (line in Coconut source)
            spec.headerSep,  #320 (line in Coconut source)
            spec.bothHeadersRight,  #321 (line in Coconut source)
            spec.rowHeaderSep),  #322 (line in Coconut source)
        bothHeadersL=down(spec.bothHeadersLeft),  #324 (line in Coconut source)
        bothHeadersR=down(spec.bothHeadersRight),  #325 (line in Coconut source)
        bothHeadersT=across(spec.bothHeadersTop),  #326 (line in Coconut source)
        bothHeadersB=across(spec.bothHeadersBottom),  #327 (line in Coconut source)
        groupL=down(spec.groupLeft),  #328 (line in Coconut source)
        groupR=down(spec.groupRight),  #329 (line in Coconut source)
        groupC=down,  #330 (line in Coconut source)
        groupSepH=across,  #331 (line in Coconut source)
        groupSepC=lambda h, v: join(h, h, v, v),  #332 (line in Coconut source)
        groupSepLC=lambda h: join(NoLine(), h, spec.groupLeft, spec.groupLeft),  #333 (line in Coconut source)
        groupSepRC=lambda h: join(h, NoLine(), spec.groupRight, spec.groupRight),  #334 (line in Coconut source)
        groupTopC=_coconut_partial(join, spec.groupTop, spec.groupTop, NoLine()),  #335 (line in Coconut source)
        groupTopL=join(NoLine(), spec.groupTop, NoLine(), spec.groupLeft),  #336 (line in Coconut source)
        groupTopR=join(spec.groupTop, NoLine(), NoLine(), spec.groupRight),  #337 (line in Coconut source)
        groupTopH=across(spec.groupTop),  #338 (line in Coconut source)
        groupBottomC=lambda v: join(spec.groupBottom, spec.groupBottom, v, NoLine()),  #339 (line in Coconut source)
        groupBottomL=join(NoLine(), spec.groupBottom, spec.groupLeft, NoLine()),  #340 (line in Coconut source)
        groupBottomR=join(spec.groupBottom, NoLine(), spec.groupRight, NoLine()),  #341 (line in Coconut source)
        groupBottomH=across(spec.groupBottom))  #342 (line in Coconut source)


#: asciiTableStyleFromSpec, roundedAsciiTableStyleFromSpec, unicodeTableStyleFromSpec
#:     :: TableStyleSpec -> TableStyle LineStyle LineStyle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableStyleFromSpec)  #266 (line in Coconut source)


asciiTableStyleFromSpec: _coconut.typing.Callable[[TableStyleSpec], TableStyle[LineStyle, LineStyle]] = (  #348 (line in Coconut source)
    _coconut_partial(tableStyleFromSpec, asciiHorizontal, asciiVertical, asciiJoinString4))  #349 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)
roundedAsciiTableStyleFromSpec: _coconut.typing.Callable[[TableStyleSpec], TableStyle[LineStyle, LineStyle]] = (  #351 (line in Coconut source)
    _coconut_partial(tableStyleFromSpec, asciiHorizontal, asciiVertical, roundedAsciiJoinString4))  #352 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)
unicodeTableStyleFromSpec: _coconut.typing.Callable[[TableStyleSpec], TableStyle[LineStyle, LineStyle]] = (  #354 (line in Coconut source)
    _coconut_partial(tableStyleFromSpec, unicodeHorizontal, unicodeVertical, unicodeJoinString4))  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)

_single = simpleTableStyleSpec(SingleLine(), SingleLine())  #358 (line in Coconut source)

#: asciiS, asciiRoundS, asciiDoubleS, unicodeS, ... :: TableStyle LineStyle LineStyle
asciiS: TableStyle[LineStyle, LineStyle] = asciiTableStyleFromSpec(_single)  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)
asciiRoundS: TableStyle[LineStyle, LineStyle] = roundedAsciiTableStyleFromSpec(_single)  #362 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)
asciiDoubleS: TableStyle[LineStyle, LineStyle] = asciiTableStyleFromSpec(  #363 (line in Coconut source)
    simpleTableStyleSpec(DoubleLine(), SingleLine()))  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)
unicodeS: TableStyle[LineStyle, LineStyle] = unicodeTableStyleFromSpec(  #366 (line in Coconut source)
    setTableStyleSpecSeparator(DoubleLine(), _single))  #367 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #366 (line in Coconut source)
unicodeBoldHeaderS: TableStyle[LineStyle, LineStyle] = inheritStyleHeaderGroup(  #369 (line in Coconut source)
    makeLineBold,  #370 (line in Coconut source)
    ident,  #371 (line in Coconut source)
    makeLineBold,  #372 (line in Coconut source)
    ident,  #373 (line in Coconut source)
    unicodeTableStyleFromSpec(simpleTableStyleSpec(HeavyLine(), SingleLine())))  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)
unicodeRoundS: TableStyle[LineStyle, LineStyle] = withRoundCorners(unicodeS)  #376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #376 (line in Coconut source)
unicodeBoldS: TableStyle[LineStyle, LineStyle] = unicodeTableStyleFromSpec(  #377 (line in Coconut source)
    simpleTableStyleSpec(HeavyLine(), HeavyLine()))  #378 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #377 (line in Coconut source)
#: -- (separates rows only by the lines between the columns)
unicodeBoldStripedS: TableStyle[LineStyle, LineStyle] = unicodeBoldS._replace(  #381 (line in Coconut source)
    groupSepLC=const(unicodeVertical(HeavyLine())),  #382 (line in Coconut source)
    groupSepRC=const(unicodeVertical(HeavyLine())),  #383 (line in Coconut source)
    groupSepC=lambda _, col: unicodeVertical(col))  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #381 (line in Coconut source)
unicodeDoubleFrameS: TableStyle[LineStyle, LineStyle] = unicodeTableStyleFromSpec(  #386 (line in Coconut source)
    simpleTableStyleSpec(DoubleLine(), DoubleLine()))  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "TableStyle",  #392 (line in Coconut source)
    "asciiS",  #393 (line in Coconut source)
    "asciiRoundS",  #394 (line in Coconut source)
    "asciiDoubleS",  #395 (line in Coconut source)
    "unicodeS",  #396 (line in Coconut source)
    "unicodeBoldHeaderS",  #397 (line in Coconut source)
    "unicodeRoundS",  #398 (line in Coconut source)
    "unicodeBoldS",  #399 (line in Coconut source)
    "unicodeBoldStripedS",  #400 (line in Coconut source)
    "unicodeDoubleFrameS",  #401 (line in Coconut source)
    "withoutBorders",  #402 (line in Coconut source)
    "withoutTopBorder",  #403 (line in Coconut source)
    "withoutBottomBorder",  #404 (line in Coconut source)
    "withoutLeftBorder",  #405 (line in Coconut source)
    "withoutRightBorder",  #406 (line in Coconut source)
    "withRoundCorners",  #407 (line in Coconut source)
    "inheritStyle",  #408 (line in Coconut source)
    "inheritStyleHeaderGroup",  #409 (line in Coconut source)
    "asciiTableStyleFromSpec",  #410 (line in Coconut source)
    "roundedAsciiTableStyleFromSpec",  #411 (line in Coconut source)
    "unicodeTableStyleFromSpec",  #412 (line in Coconut source)
    "tableStyleFromSpec",  #413 (line in Coconut source)
    "TableStyleSpec",  #414 (line in Coconut source)
    "simpleTableStyleSpec",  #415 (line in Coconut source)
    "setTableStyleSpecSeparator"]  #416 (line in Coconut source)
