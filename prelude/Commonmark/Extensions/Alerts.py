#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x795bd5ec

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Commonmark.Syntax import SyntaxSpec  #31 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #33 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #40 (line in Coconut source)
from prelude.Text.Parsec import lazy  #41 (line in Coconut source)
from prelude.Text.Parsec import option  #41 (line in Coconut source)
from prelude.Text.Parsec import try_  #41 (line in Coconut source)


class _coconut_union_AlertType(_coconut.union_base):  #44 (line in Coconut source)
    """
    data AlertType = NoteAlert | TipAlert | ImportantAlert | WarningAlert | CautionAlert
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoteAlert], _coconut.typing.Type[TipAlert], _coconut.typing.Type[ImportantAlert], _coconut.typing.Type[WarningAlert], _coconut.typing.Type[CautionAlert]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AlertType]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('NoteAlert', 'TipAlert', 'ImportantAlert', 'WarningAlert', 'CautionAlert')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AlertType = _coconut.class_named(_coconut_py_str('AlertType'))(_coconut_union_AlertType)  #44 (line in Coconut source)
class NoteAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("NoteAlert", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class TipAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("TipAlert", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class ImportantAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("ImportantAlert", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class WarningAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("WarningAlert", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class CautionAlert(_coconut_union_AlertType, _coconut.collections.namedtuple("CautionAlert", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    AlertType = NoteAlert | TipAlert | ImportantAlert | WarningAlert | CautionAlert  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_AlertType.__union_variants__ = (NoteAlert, TipAlert, ImportantAlert, WarningAlert, CautionAlert)  #44 (line in Coconut source)
    _coconut_union_AlertType.__union__ = _coconut_union_AlertType  #44 (line in Coconut source)
    AlertType = _coconut_union_AlertType  #44 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    def alertName(kind: AlertType) -> str:  #55 (line in Coconut source)
        """
    alertName :: AlertType -> Text
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(kind, NoteAlert) or _coconut.isinstance(kind, TipAlert) or _coconut.isinstance(kind, ImportantAlert) or _coconut.isinstance(kind, WarningAlert) or _coconut.isinstance(kind, CautionAlert):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #55 (line in Coconut source)
        if _coconut.isinstance(kind, NoteAlert):  #60 (line in Coconut source)
            return "Note"  #60 (line in Coconut source)
        if _coconut.isinstance(kind, TipAlert):  #61 (line in Coconut source)
            return "Tip"  #61 (line in Coconut source)
        if _coconut.isinstance(kind, ImportantAlert):  #62 (line in Coconut source)
            return "Important"  #62 (line in Coconut source)
        if _coconut.isinstance(kind, WarningAlert):  #63 (line in Coconut source)
            return "Warning"  #63 (line in Coconut source)
        if _coconut.isinstance(kind, CautionAlert):  #64 (line in Coconut source)
            return "Caution"  #64 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'AlertType', "return": 'str'})  #55 (line in Coconut source)
    def alertName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    alertName :: AlertType -> Text
    """  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoteAlert):  #60 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoteAlert and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoteAlert, 'NoteAlert', 0)  #60 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)

                return "Note"  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TipAlert):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TipAlert and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, TipAlert, 'TipAlert', 0)  #61 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                return "Tip"  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ImportantAlert):  #62 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ImportantAlert and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, ImportantAlert, 'ImportantAlert', 0)  #62 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return "Important"  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, WarningAlert):  #63 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is WarningAlert and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, WarningAlert, 'WarningAlert', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return "Warning"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CautionAlert):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is CautionAlert and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, CautionAlert, 'CautionAlert', 0)  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return "Caution"  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alertName', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




def alertClass(kind: AlertType) -> str:  #67 (line in Coconut source)
    """
    alertClass :: AlertType -> Text
    """  #70 (line in Coconut source)
    return "alert-" + alertName(kind).lower()  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alertClass)  #67 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    def _svg_path(kind: AlertType) -> str:  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(kind, NoteAlert) or _coconut.isinstance(kind, TipAlert) or _coconut.isinstance(kind, ImportantAlert) or _coconut.isinstance(kind, WarningAlert) or _coconut.isinstance(kind, CautionAlert):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #74 (line in Coconut source)
        if _coconut.isinstance(kind, NoteAlert):  #76 (line in Coconut source)
            return ("M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 "  #77 (line in Coconut source)
                + "1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 "  #78 (line in Coconut source)
                + "0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #79 (line in Coconut source)
        if _coconut.isinstance(kind, TipAlert):  #81 (line in Coconut source)
            return ("M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.53"  #82 (line in Coconut source)
                + "7.896.621 1.49a.75.75 0 0 1-1.484.211c-.04-.282-.163-.547-.37-.847a8.456 8.456 0 0 0-.542-.68c-.084-"  #83 (line in Coconut source)
                + ".1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-."  #84 (line in Coconut source)
                + "701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.751"  #85 (line in Coconut source)
                + ".751 0 0 1-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-"  #86 (line in Coconut source)
                + ".253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75ZM5.75 12h4.5a.75.75 0 0 1 0 1.5h-4.5a.75.7"  #87 (line in Coconut source)
                + "5 0 0 1 0-1.5ZM6 15.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 0 1.5h-2.5a.75.75 0 0 1-.75-.75Z")  #88 (line in Coconut source)
        if _coconut.isinstance(kind, ImportantAlert):  #90 (line in Coconut source)
            return ("M0 1.75C0 .784.784 0 1.75 0h12.5C15.216 0 16 .784 16 1.75v9.5A1.75 1.75 0 0 1 14.25 13H8.06l-2.573 2"  #91 (line in Coconut source)
                + ".573A1.458 1.458 0 0 1 3 14.543V13H1.75A1.75 1.75 0 0 1 0 11.25Zm1.75-.25a.25.25 0 0 0-.25.25v9.5c0 "  #92 (line in Coconut source)
                + ".138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h6.5a.25.25 0 0 0 .25-."  #93 (line in Coconut source)
                + "25v-9.5a.25.25 0 0 0-.25-.25Zm7 2.25v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 9a1 1 0 1 1-2"  #94 (line in Coconut source)
                + " 0 1 1 0 0 1 2 0Z")  #95 (line in Coconut source)
        if _coconut.isinstance(kind, WarningAlert):  #97 (line in Coconut source)
            return ("M6.457 1.047c.659-1.234 2.427-1.234 3.086 0l6.082 11.378A1.75 1.75 0 0 1 14.082 15H1.918a1.75 1.75 0"  #98 (line in Coconut source)
                + " 0 1-1.543-2.575Zm1.763.707a.25.25 0 0 0-.44 0L1.698 13.132a.25.25 0 0 0 .22.368h12.164a.25.25 0 0 0"  #99 (line in Coconut source)
                + " .22-.368Zm.53 3.996v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 11a1 1 0 1 1-2 0 1 1 0 0 1 2 "  #100 (line in Coconut source)
                + "0Z")  #101 (line in Coconut source)
        if _coconut.isinstance(kind, CautionAlert):  #103 (line in Coconut source)
            return ("M4.47.22A.749.749 0 0 1 5 0h6c.199 0 .389.079.53.22l4.25 4.25c.141.14.22.331.22.53v6a.749.749 0 0 1-"  #104 (line in Coconut source)
                + ".22.53l-4.25 4.25A.749.749 0 0 1 11 16H5a.749.749 0 0 1-.53-.22L.22 11.53A.749.749 0 0 1 0 11V5c0-.1"  #105 (line in Coconut source)
                + "99.079-.389.22-.53Zm.84 1.28L1.5 5.31v5.38l3.81 3.81h5.38l3.81-3.81V5.31L10.69 1.5ZM8 4a.75.75 0 0 1"  #106 (line in Coconut source)
                + " .75.75v3.5a.75.75 0 0 1-1.5 0v-3.5A.75.75 0 0 1 8 4Zm0 8a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #107 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'AlertType', "return": 'str'})  #74 (line in Coconut source)
    def _svg_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_1:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, NoteAlert):  #76 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is NoteAlert and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, NoteAlert, 'NoteAlert', 0)  #76 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)

                return ("M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8Zm8-6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13ZM6.5 7.75A.75.75 0 0 "  #77 (line in Coconut source)
                    + "1 7.25 7h1a.75.75 0 0 1 .75.75v2.75h.25a.75.75 0 0 1 0 1.5h-2a.75.75 0 0 1 0-1.5h.25v-2h-.25a.75.75 "  #78 (line in Coconut source)
                    + "0 0 1-.75-.75ZM8 6a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TipAlert):  #81 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TipAlert and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, TipAlert, 'TipAlert', 0)  #81 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)

                return ("M8 1.5c-2.363 0-4 1.69-4 3.75 0 .984.424 1.625.984 2.304l.214.253c.223.264.47.556.673.848.284.411.53"  #82 (line in Coconut source)
                    + "7.896.621 1.49a.75.75 0 0 1-1.484.211c-.04-.282-.163-.547-.37-.847a8.456 8.456 0 0 0-.542-.68c-.084-"  #83 (line in Coconut source)
                    + ".1-.173-.205-.268-.32C3.201 7.75 2.5 6.766 2.5 5.25 2.5 2.31 4.863 0 8 0s5.5 2.31 5.5 5.25c0 1.516-."  #84 (line in Coconut source)
                    + "701 2.5-1.328 3.259-.095.115-.184.22-.268.319-.207.245-.383.453-.541.681-.208.3-.33.565-.37.847a.751"  #85 (line in Coconut source)
                    + ".751 0 0 1-1.485-.212c.084-.593.337-1.078.621-1.489.203-.292.45-.584.673-.848.075-.088.147-.173.213-"  #86 (line in Coconut source)
                    + ".253.561-.679.985-1.32.985-2.304 0-2.06-1.637-3.75-4-3.75ZM5.75 12h4.5a.75.75 0 0 1 0 1.5h-4.5a.75.7"  #87 (line in Coconut source)
                    + "5 0 0 1 0-1.5ZM6 15.25a.75.75 0 0 1 .75-.75h2.5a.75.75 0 0 1 0 1.5h-2.5a.75.75 0 0 1-.75-.75Z")  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ImportantAlert):  #90 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ImportantAlert and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, ImportantAlert, 'ImportantAlert', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)

                return ("M0 1.75C0 .784.784 0 1.75 0h12.5C15.216 0 16 .784 16 1.75v9.5A1.75 1.75 0 0 1 14.25 13H8.06l-2.573 2"  #91 (line in Coconut source)
                    + ".573A1.458 1.458 0 0 1 3 14.543V13H1.75A1.75 1.75 0 0 1 0 11.25Zm1.75-.25a.25.25 0 0 0-.25.25v9.5c0 "  #92 (line in Coconut source)
                    + ".138.112.25.25.25h2a.75.75 0 0 1 .75.75v2.19l2.72-2.72a.749.749 0 0 1 .53-.22h6.5a.25.25 0 0 0 .25-."  #93 (line in Coconut source)
                    + "25v-9.5a.25.25 0 0 0-.25-.25Zm7 2.25v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 9a1 1 0 1 1-2"  #94 (line in Coconut source)
                    + " 0 1 1 0 0 1 2 0Z")  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, WarningAlert):  #97 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is WarningAlert and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, WarningAlert, 'WarningAlert', 0)  #97 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)

                return ("M6.457 1.047c.659-1.234 2.427-1.234 3.086 0l6.082 11.378A1.75 1.75 0 0 1 14.082 15H1.918a1.75 1.75 0"  #98 (line in Coconut source)
                    + " 0 1-1.543-2.575Zm1.763.707a.25.25 0 0 0-.44 0L1.698 13.132a.25.25 0 0 0 .22.368h12.164a.25.25 0 0 0"  #99 (line in Coconut source)
                    + " .22-.368Zm.53 3.996v2.5a.75.75 0 0 1-1.5 0v-2.5a.75.75 0 0 1 1.5 0ZM9 11a1 1 0 1 1-2 0 1 1 0 0 1 2 "  #100 (line in Coconut source)
                    + "0Z")  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CautionAlert):  #103 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is CautionAlert and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, CautionAlert, 'CautionAlert', 0)  #103 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)

                return ("M4.47.22A.749.749 0 0 1 5 0h6c.199 0 .389.079.53.22l4.25 4.25c.141.14.22.331.22.53v6a.749.749 0 0 1-"  #104 (line in Coconut source)
                    + ".22.53l-4.25 4.25A.749.749 0 0 1 11 16H5a.749.749 0 0 1-.53-.22L.22 11.53A.749.749 0 0 1 0 11V5c0-.1"  #105 (line in Coconut source)
                    + "99.079-.389.22-.53Zm.84 1.28L1.5 5.31v5.38l3.81 3.81h5.38l3.81-3.81V5.31L10.69 1.5ZM8 4a.75.75 0 0 1"  #106 (line in Coconut source)
                    + " .75.75v3.5a.75.75 0 0 1-1.5 0v-3.5A.75.75 0 0 1 8 4Zm0 8a1 1 0 1 1 0-2 1 1 0 0 1 0 2Z")  #107 (line in Coconut source)



        if _coconut_match_check_1 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _svg_path', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def _svg(kind: AlertType) -> Html:  #111 (line in Coconut source)
    return _coconut_tail_call_of(addAttributes)([  #112 (line in Coconut source)
            ("viewBox", "0 0 16 16"),  #114 (line in Coconut source)
            ("width", "16"),  #115 (line in Coconut source)
            ("height", "16"),  #116 (line in Coconut source)
            ("aria-hidden", "true")],  #117 (line in Coconut source)
        htmlBlock(  #119 (line in Coconut source)
            "svg",  #120 (line in Coconut source)
            mappend(  #121 (line in Coconut source)
                htmlRaw("\n"),  #122 (line in Coconut source)
                addAttribute(("d", _svg_path(kind)), htmlBlock("path", htmlRaw(""))))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_svg)  #111 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def alertSvgText(kind: AlertType) -> str:  #129 (line in Coconut source)
    """
    alertSvgText :: AlertType -> Text
    -- its icon
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(_svg(kind))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alertSvgText)  #129 (line in Coconut source)


@overloaded  #137 (line in Coconut source)
@_coconut_tco  #138 (line in Coconut source)
def alert(contents: T.Any, kind: AlertType) -> T.Any:  #138 (line in Coconut source)
    """
    alert :: HasAlerts il bl => AlertType -> bl -> bl
    -- but what it says is first here, whose type implements this with __alert__
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasAlerts", contents)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alert)  #137 (line in Coconut source)


@instance(Html)  #146 (line in Coconut source)
class _HtmlAlerts():  #147 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def __alert__(self: T.Any, kind: AlertType) -> Html:  #148 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "alert " + alertClass(kind)), htmlBlock("div", mconcat([  #149 (line in Coconut source)
            htmlRaw("\n"),  #150 (line in Coconut source)
            addAttribute(("class", "alert-title"), htmlBlock("p", mconcat([  #151 (line in Coconut source)
                htmlRaw("\n"), _svg(kind), htmlText(alertName(kind))]))),  #152 (line in Coconut source)
            self])))  #154 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

_kinds: T.Dict[str, AlertType] = {  #158 (line in Coconut source)
    alertName(kind).upper(): kind  #159 (line in Coconut source)
    for kind in [  #160 (line in Coconut source)
        NoteAlert(), TipAlert(), ImportantAlert(), WarningAlert(), CautionAlert()]}  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)

_marker = _quote_marker(option(0, gobbleSpaces(1)))  #165 (line in Coconut source)


@lazy  #168 (line in Coconut source)
@do  #169 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #170 (line in Coconut source)
    pos = await _marker  #171 (line in Coconut source)
    await symbol("[")  #172 (line in Coconut source)
    await symbol("!")  #173 (line in Coconut source)
    kind = await satisfyWord(lambda word: word.upper() in _kinds)  #174 (line in Coconut source)
    await symbol("]")  #175 (line in Coconut source)
    await skipSpaces  #176 (line in Coconut source)
    await atLineEnd  #177 (line in Coconut source)
    await addNodeToStack(  #178 (line in Coconut source)
        _new_node(alertBlockSpec, pos, blockData=_kinds[kind.tokContents.upper()]))  #179 (line in Coconut source)
    return pure(BlockStartMatch())  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #168 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _render(node: BlockNode) -> BlockParser[T.Any]:  #184 (line in Coconut source)
    return _coconut_tail_call_of(_render_all(node).__fmap__)(_coconut_complex_partial(alert, {1: node.rootLabel.blockData}, 2, ()))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #184 (line in Coconut source)


alertBlockSpec = BlockSpec(  #188 (line in Coconut source)
    "Alert",  #189 (line in Coconut source)
    _start,  #190 (line in Coconut source)
    _render,  #191 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(">"),]),  #192 (line in Coconut source)
    const(True),  #193 (line in Coconut source)
    blockContinue=lambda node: try_(_marker).__fmap__(lambda pos: (pos, node)))  #194 (line in Coconut source)

#: alertSpec :: (Monad m, IsBlock il bl, IsInline il, HasAlerts il bl) => SyntaxSpec m il bl
alertSpec = SyntaxSpec(syntaxBlockSpecs=[alertBlockSpec,])  #198 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "AlertType",  #202 (line in Coconut source)
    "alertName",  #203 (line in Coconut source)
    "alertClass",  #204 (line in Coconut source)
    "alertSvgText",  #205 (line in Coconut source)
    "alert",  #206 (line in Coconut source)
    "alertBlockSpec",  #207 (line in Coconut source)
    "alertSpec",  #208 (line in Coconut source)
    "NoteAlert",  #209 (line in Coconut source)
    "TipAlert",  #210 (line in Coconut source)
    "ImportantAlert",  #211 (line in Coconut source)
    "WarningAlert",  #212 (line in Coconut source)
    "CautionAlert"]  #213 (line in Coconut source)
