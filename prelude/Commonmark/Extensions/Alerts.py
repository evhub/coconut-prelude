#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f7b3543

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Alerts.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Alerts: GitHub's notes, quotes whose first line is
"[!NOTE]", "[!TIP]", "[!IMPORTANT]", "[!WARNING]", or "[!CAUTION]".
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import instance  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.instances import overloaded  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import nonindentedStart  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _quote_marker  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _render_all  #11 (line in Coconut source)
from prelude.Commonmark.Html import Html  #23 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #23 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  #23 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #23 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  #23 (line in Coconut source)
from prelude.Commonmark.Html import renderHtml  #23 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #24 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #25 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #26 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #26 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #26 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #26 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #26 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #27 (line in Coconut source)
from prelude.Text.Parsec import lazy  #28 (line in Coconut source)
from prelude.Text.Parsec import option  #28 (line in Coconut source)
from prelude.Text.Parsec import try_  #28 (line in Coconut source)


class _coconut_union_AlertType(_coconut.union_base):  #31 (line in Coconut source)
    """
    data AlertType = NoteAlert | TipAlert | ImportantAlert | WarningAlert | CautionAlert
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoteAlert], _coconut.typing.Type[TipAlert], _coconut.typing.Type[ImportantAlert], _coconut.typing.Type[WarningAlert], _coconut.typing.Type[CautionAlert]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AlertType]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('NoteAlert', 'TipAlert', 'ImportantAlert', 'WarningAlert', 'CautionAlert')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AlertType'))(_coconut_union_AlertType)  #31 (line in Coconut source)
class NoteAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("NoteAlert", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class TipAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("TipAlert", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class ImportantAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("ImportantAlert", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class WarningAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("WarningAlert", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class CautionAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("CautionAlert", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    AlertType = NoteAlert | TipAlert | ImportantAlert | WarningAlert | CautionAlert  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_AlertType.__union_variants__ = (NoteAlert, TipAlert, ImportantAlert, WarningAlert, CautionAlert)  #31 (line in Coconut source)
    _coconut_union_AlertType.__union__ = _coconut_union_AlertType  #31 (line in Coconut source)
    AlertType = _coconut_union_AlertType  #31 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    def alertName(kind: AlertType) -> str:  #42 (line in Coconut source)
        """
    alertName :: AlertType -> Text
    """  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(kind, NoteAlert) or _coconut.isinstance(kind, TipAlert) or _coconut.isinstance(kind, ImportantAlert) or _coconut.isinstance(kind, WarningAlert) or _coconut.isinstance(kind, CautionAlert):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #42 (line in Coconut source)
        if _coconut.isinstance(kind, NoteAlert):  #47 (line in Coconut source)
            return "Note"  #47 (line in Coconut source)
        if _coconut.isinstance(kind, TipAlert):  #48 (line in Coconut source)
            return "Tip"  #48 (line in Coconut source)
        if _coconut.isinstance(kind, ImportantAlert):  #49 (line in Coconut source)
            return "Important"  #49 (line in Coconut source)
        if _coconut.isinstance(kind, WarningAlert):  #50 (line in Coconut source)
            return "Warning"  #50 (line in Coconut source)
        if _coconut.isinstance(kind, CautionAlert):  #51 (line in Coconut source)
            return "Caution"  #51 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'AlertType', "return": 'str'})  #42 (line in Coconut source)
    def alertName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        """
    alertName :: AlertType -> Text
    """  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoteAlert):  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoteAlert and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoteAlert, 'NoteAlert', 0)  #47 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)

                return "Note"  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TipAlert):  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TipAlert and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, TipAlert, 'TipAlert', 0)  #48 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)

                return "Tip"  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ImportantAlert):  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ImportantAlert and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, ImportantAlert, 'ImportantAlert', 0)  #49 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)

                return "Important"  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, WarningAlert):  #50 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is WarningAlert and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, WarningAlert, 'WarningAlert', 0)  #50 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return "Warning"  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CautionAlert):  #51 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is CautionAlert and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, CautionAlert, 'CautionAlert', 0)  #51 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)

                return "Caution"  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alertName:', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




def alertClass(kind: AlertType) -> str:  #54 (line in Coconut source)
    """
    alertClass :: AlertType -> Text
    """  #57 (line in Coconut source)
    return "alert-" + alertName(kind).lower()  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alertClass)  #54 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def _svg_path(kind: AlertType) -> str:  #61 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #61 (line in Coconut source)
            if _coconut.isinstance(kind, NoteAlert) or _coconut.isinstance(kind, TipAlert) or _coconut.isinstance(kind, ImportantAlert) or _coconut.isinstance(kind, WarningAlert) or _coconut.isinstance(kind, CautionAlert):  #61 (line in Coconut source)
                pass  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #61 (line in Coconut source)
        if _coconut.isinstance(kind, NoteAlert):  #63 (line in Coconut source)
            return ("M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 "  #64 (line in Coconut source)
                + "1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 "  #65 (line in Coconut source)
                + "0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #66 (line in Coconut source)
        if _coconut.isinstance(kind, TipAlert):  #68 (line in Coconut source)
            return ("M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.53"  #69 (line in Coconut source)
                + "7.896.621 1.49a.75.75 0 0 1-1.484.211c-.04-.282-.163-.547-.37-.847a8.456 8.456 0 0 0-.542-.68c-.084-"  #70 (line in Coconut source)
                + ".1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-."  #71 (line in Coconut source)
                + "701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.751"  #72 (line in Coconut source)
                + ".751 0 0 1-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-"  #73 (line in Coconut source)
                + ".253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75ZM5.75 12h4.5a.75.75 0 0 1 0 1.5h-4.5a.75.7"  #74 (line in Coconut source)
                + "5 0 0 1 0-1.5ZM6 15.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 0 1.5h-2.5a.75.75 0 0 1-.75-.75Z")  #75 (line in Coconut source)
        if _coconut.isinstance(kind, ImportantAlert):  #77 (line in Coconut source)
            return ("M0 1.75C0 .784.784 0 1.75 0h12.5C15.216 0 16 .784 16 1.75v9.5A1.75 1.75 0 0 1 14.25 13H8.06l-2.573 2"  #78 (line in Coconut source)
                + ".573A1.458 1.458 0 0 1 3 14.543V13H1.75A1.75 1.75 0 0 1 0 11.25Zm1.75-.25a.25.25 0 0 0-.25.25v9.5c0 "  #79 (line in Coconut source)
                + ".138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h6.5a.25.25 0 0 0 .25-."  #80 (line in Coconut source)
                + "25v-9.5a.25.25 0 0 0-.25-.25Zm7 2.25v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 9a1 1 0 1 1-2"  #81 (line in Coconut source)
                + " 0 1 1 0 0 1 2 0Z")  #82 (line in Coconut source)
        if _coconut.isinstance(kind, WarningAlert):  #84 (line in Coconut source)
            return ("M6.457 1.047c.659-1.234 2.427-1.234 3.086 0l6.082 11.378A1.75 1.75 0 0 1 14.082 15H1.918a1.75 1.75 0"  #85 (line in Coconut source)
                + " 0 1-1.543-2.575Zm1.763.707a.25.25 0 0 0-.44 0L1.698 13.132a.25.25 0 0 0 .22.368h12.164a.25.25 0 0 0"  #86 (line in Coconut source)
                + " .22-.368Zm.53 3.996v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 11a1 1 0 1 1-2 0 1 1 0 0 1 2 "  #87 (line in Coconut source)
                + "0Z")  #88 (line in Coconut source)
        if _coconut.isinstance(kind, CautionAlert):  #90 (line in Coconut source)
            return ("M4.47.22A.749.749 0 0 1 5 0h6c.199 0 .389.079.53.22l4.25 4.25c.141.14.22.331.22.53v6a.749.749 0 0 1-"  #91 (line in Coconut source)
                + ".22.53l-4.25 4.25A.749.749 0 0 1 11 16H5a.749.749 0 0 1-.53-.22L.22 11.53A.749.749 0 0 1 0 11V5c0-.1"  #92 (line in Coconut source)
                + "99.079-.389.22-.53Zm.84 1.28L1.5 5.31v5.38l3.81 3.81h5.38l3.81-3.81V5.31L10.69 1.5ZM8 4a.75.75 0 0 1"  #93 (line in Coconut source)
                + " .75.75v3.5a.75.75 0 0 1-1.5 0v-3.5A.75.75 0 0 1 8 4Zm0 8a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'AlertType', "return": 'str'})  #61 (line in Coconut source)
    def _svg_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, NoteAlert):  #63 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is NoteAlert and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, NoteAlert, 'NoteAlert', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)

                return ("M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 "  #64 (line in Coconut source)
                    + "1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 "  #65 (line in Coconut source)
                    + "0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TipAlert):  #68 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TipAlert and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, TipAlert, 'TipAlert', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)

                return ("M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.53"  #69 (line in Coconut source)
                    + "7.896.621 1.49a.75.75 0 0 1-1.484.211c-.04-.282-.163-.547-.37-.847a8.456 8.456 0 0 0-.542-.68c-.084-"  #70 (line in Coconut source)
                    + ".1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-."  #71 (line in Coconut source)
                    + "701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.751"  #72 (line in Coconut source)
                    + ".751 0 0 1-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-"  #73 (line in Coconut source)
                    + ".253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75ZM5.75 12h4.5a.75.75 0 0 1 0 1.5h-4.5a.75.7"  #74 (line in Coconut source)
                    + "5 0 0 1 0-1.5ZM6 15.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 0 1.5h-2.5a.75.75 0 0 1-.75-.75Z")  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ImportantAlert):  #77 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ImportantAlert and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, ImportantAlert, 'ImportantAlert', 0)  #77 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)

                return ("M0 1.75C0 .784.784 0 1.75 0h12.5C15.216 0 16 .784 16 1.75v9.5A1.75 1.75 0 0 1 14.25 13H8.06l-2.573 2"  #78 (line in Coconut source)
                    + ".573A1.458 1.458 0 0 1 3 14.543V13H1.75A1.75 1.75 0 0 1 0 11.25Zm1.75-.25a.25.25 0 0 0-.25.25v9.5c0 "  #79 (line in Coconut source)
                    + ".138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h6.5a.25.25 0 0 0 .25-."  #80 (line in Coconut source)
                    + "25v-9.5a.25.25 0 0 0-.25-.25Zm7 2.25v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 9a1 1 0 1 1-2"  #81 (line in Coconut source)
                    + " 0 1 1 0 0 1 2 0Z")  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, WarningAlert):  #84 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is WarningAlert and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, WarningAlert, 'WarningAlert', 0)  #84 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)

                return ("M6.457 1.047c.659-1.234 2.427-1.234 3.086 0l6.082 11.378A1.75 1.75 0 0 1 14.082 15H1.918a1.75 1.75 0"  #85 (line in Coconut source)
                    + " 0 1-1.543-2.575Zm1.763.707a.25.25 0 0 0-.44 0L1.698 13.132a.25.25 0 0 0 .22.368h12.164a.25.25 0 0 0"  #86 (line in Coconut source)
                    + " .22-.368Zm.53 3.996v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 11a1 1 0 1 1-2 0 1 1 0 0 1 2 "  #87 (line in Coconut source)
                    + "0Z")  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CautionAlert):  #90 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is CautionAlert and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, CautionAlert, 'CautionAlert', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)

                return ("M4.47.22A.749.749 0 0 1 5 0h6c.199 0 .389.079.53.22l4.25 4.25c.141.14.22.331.22.53v6a.749.749 0 0 1-"  #91 (line in Coconut source)
                    + ".22.53l-4.25 4.25A.749.749 0 0 1 11 16H5a.749.749 0 0 1-.53-.22L.22 11.53A.749.749 0 0 1 0 11V5c0-.1"  #92 (line in Coconut source)
                    + "99.079-.389.22-.53Zm.84 1.28L1.5 5.31v5.38l3.81 3.81h5.38l3.81-3.81V5.31L10.69 1.5ZM8 4a.75.75 0 0 1"  #93 (line in Coconut source)
                    + " .75.75v3.5a.75.75 0 0 1-1.5 0v-3.5A.75.75 0 0 1 8 4Zm0 8a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _svg_path:', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




@_coconut_tco  #98 (line in Coconut source)
def _svg(kind: AlertType) -> Html:  #98 (line in Coconut source)
    return _coconut_tail_call_of(addAttributes)(  #99 (line in Coconut source)
        [("viewBox", "0 0 16 16"), ("width", "16"), ("height", "16"), ("aria-hidden", "true")],  #100 (line in Coconut source)
        htmlBlock("svg", mappend(htmlRaw("\n"), addAttribute(("d", _svg_path(kind)), htmlBlock("path", htmlRaw(""))))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def alertSvgText(kind: AlertType) -> str:  #105 (line in Coconut source)
    """
    alertSvgText :: AlertType -> Text
    -- its icon
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(_svg(kind))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alertSvgText)  #105 (line in Coconut source)


@overloaded  #113 (line in Coconut source)
@_coconut_tco  #114 (line in Coconut source)
def alert(contents: T.Any, kind: AlertType) -> T.Any:  #114 (line in Coconut source)
    """
    alert :: HasAlerts il bl => AlertType -> bl -> bl
    -- but what it says is first here, whose type implements this with __alert__
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasAlerts", contents)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alert)  #113 (line in Coconut source)


@instance(Html)  #122 (line in Coconut source)
class _HtmlAlerts():  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __alert__(self: T.Any, kind: AlertType) -> Html:  #124 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "alert " + alertClass(kind)), htmlBlock("div", mconcat([  #125 (line in Coconut source)
            htmlRaw("\n"),  #126 (line in Coconut source)
            addAttribute(("class", "alert-title"), htmlBlock("p", mconcat([  #127 (line in Coconut source)
                htmlRaw("\n"), _svg(kind), htmlText(alertName(kind))]))),  #128 (line in Coconut source)
            self])))  #130 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

_kinds: T.Dict[str, AlertType] = {  #134 (line in Coconut source)
    alertName(kind).upper(): kind  #135 (line in Coconut source)
    for kind in [NoteAlert(), TipAlert(), ImportantAlert(), WarningAlert(), CautionAlert()]}  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

_marker = _quote_marker(option(0, gobbleSpaces(1)))  #139 (line in Coconut source)


@lazy  #142 (line in Coconut source)
@do  #143 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #144 (line in Coconut source)
    pos = await _marker  #145 (line in Coconut source)
    await symbol("[")  #146 (line in Coconut source)
    await symbol("!")  #147 (line in Coconut source)
    kind = await satisfyWord(lambda word: word.upper() in _kinds)  #148 (line in Coconut source)
    await symbol("]")  #149 (line in Coconut source)
    await skipSpaces  #150 (line in Coconut source)
    await atLineEnd  #151 (line in Coconut source)
    await addNodeToStack(_new_node(alertBlockSpec, pos, blockData=_kinds[kind.tokContents.upper()]))  #152 (line in Coconut source)
    return pure(BlockStartMatch())  #153 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #142 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _render(node: BlockNode) -> BlockParser[T.Any]:  #156 (line in Coconut source)
    return _coconut_tail_call_of(_render_all(node).__fmap__)(_coconut_complex_partial(alert, {1: node.rootLabel.blockData}, 2, ()))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #156 (line in Coconut source)


alertBlockSpec = BlockSpec(  #160 (line in Coconut source)
    "Alert",  #161 (line in Coconut source)
    _start,  #162 (line in Coconut source)
    _render,  #163 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(">"),]),  #164 (line in Coconut source)
    const(True),  #165 (line in Coconut source)
    blockContinue=lambda node: try_(_marker).__fmap__(lambda pos: (pos, node)))  #166 (line in Coconut source)

#: alertSpec :: (Monad m, IsBlock il bl, IsInline il, HasAlerts il bl) => SyntaxSpec m il bl
alertSpec = SyntaxSpec(syntaxBlockSpecs=[alertBlockSpec,])  #170 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "AlertType",  #174 (line in Coconut source)
    "alertName",  #175 (line in Coconut source)
    "alertClass",  #176 (line in Coconut source)
    "alertSvgText",  #177 (line in Coconut source)
    "alert",  #178 (line in Coconut source)
    "alertBlockSpec",  #179 (line in Coconut source)
    "alertSpec",  #180 (line in Coconut source)
    "NoteAlert",  #181 (line in Coconut source)
    "TipAlert",  #182 (line in Coconut source)
    "ImportantAlert",  #183 (line in Coconut source)
    "WarningAlert",  #184 (line in Coconut source)
    "CautionAlert"]  #185 (line in Coconut source)
