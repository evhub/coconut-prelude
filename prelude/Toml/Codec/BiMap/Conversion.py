#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x442dab7d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Toml/Codec/BiMap/Conversion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.BiMap.Conversion (the tomland package): the conversions between
types and TOML's Values. The ones for lists take the one for what's in them:
_Array(_Int).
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.enum import enumFromTo  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #10 (line in Coconut source)
from prelude.base.enum import minBound  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Data.Either.Extra import mapLeft  #14 (line in Coconut source)
from prelude.Data.Int import Int64  #15 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #16 (line in Coconut source)
from prelude.Data.Time import Day as Day_  #17 (line in Coconut source)
from prelude.Data.Time import LocalTime  #17 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #17 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #17 (line in Coconut source)
from prelude.Data.Word import Word64  #18 (line in Coconut source)
from prelude.Data.Word import Word8  #18 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #19 (line in Coconut source)
from prelude.Text.Read import readEither  #20 (line in Coconut source)
from prelude.Toml.Codec.BiMap import ArbitraryError  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import BiMap  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import TomlBiMap  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import TomlBiMapError  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import WrongValue  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import iso  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import mkAnyValueBiMap  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import prism  #21 (line in Coconut source)
from prelude.Toml.Codec.BiMap import wrongConstructor  #21 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchBool  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchDay  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchDouble  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchHours  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchInteger  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchLocal  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchText  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchZoned  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import mkMatchError  #32 (line in Coconut source)
from prelude.Toml.Type.AnyValue import toMArray  #32 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #44 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyKey  #45 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Array  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Day  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Double  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Hours  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Integer  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Local  #46 (line in Coconut source)
from prelude.Toml.Type.Value import TArray  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Text  #46 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  #46 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _error(message: str) -> Either[TomlBiMapError, T.Any]:  #51 (line in Coconut source)
    return _coconut_tail_call_of(Left)(ArbitraryError(message))  #51 (line in Coconut source)


#: _Bool :: TomlBiMap Bool AnyValue
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #51 (line in Coconut source)


_Bool: TomlBiMap[bool, AnyValue] = mkAnyValueBiMap(matchBool, Bool)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

#: _Integer :: TomlBiMap Integer AnyValue
_Integer: TomlBiMap[int, AnyValue] = mkAnyValueBiMap(matchInteger, Integer)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: _Double :: TomlBiMap Double AnyValue
_Double: TomlBiMap[float, AnyValue] = mkAnyValueBiMap(matchDouble, Double)  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: _Text :: TomlBiMap Text AnyValue
_Text: TomlBiMap[str, AnyValue] = mkAnyValueBiMap(matchText, Text)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: _ZonedTime :: TomlBiMap ZonedTime AnyValue
_ZonedTime: TomlBiMap[ZonedTime, AnyValue] = mkAnyValueBiMap(matchZoned, Zoned)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

#: _LocalTime :: TomlBiMap LocalTime AnyValue
_LocalTime: TomlBiMap[LocalTime, AnyValue] = mkAnyValueBiMap(matchLocal, Local)  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)

#: _Day :: TomlBiMap Day AnyValue
_Day: TomlBiMap[Day_, AnyValue] = mkAnyValueBiMap(matchDay, Day)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

#: _TimeOfDay :: TomlBiMap TimeOfDay AnyValue
_TimeOfDay: TomlBiMap[TimeOfDay, AnyValue] = mkAnyValueBiMap(matchHours, Hours)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

# (these are the same types in Python)
_String = _LText = _Text  #79 (line in Coconut source)
_Float = _Double  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _BoundedInteger(tp: T.Any) -> TomlBiMap[T.Any, int]:  #83 (line in Coconut source)
    """
    _BoundedInteger :: (Integral a, Bounded a, Show a) => TomlBiMap a Integer
    """  #86 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(minBound(tp)), int(maxBound(tp))  #92 (line in Coconut source)


    #: _NaturalInteger :: TomlBiMap Natural Integer
    return _coconut_tail_call_of(BiMap)(_coconut_base_compose(int, (Right, 0, False)), lambda n: (  #87 (line in Coconut source)
        _error(f"Value {n} is less than minBound: {_coconut_where_low_0}") if n <  #88 (line in Coconut source)
        _coconut_where_low_0 else _error(f"Value {n} is greater than maxBound: {_coconut_where_high_0}") if n >  #89 (line in Coconut source)
        _coconut_where_high_0 else Right(tp(n))))  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_BoundedInteger)  #83 (line in Coconut source)


_NaturalInteger: TomlBiMap[Natural, int] = BiMap(  #96 (line in Coconut source)
    _coconut_base_compose(int, (Right, 0, False)),  #97 (line in Coconut source)
    lambda n: Right(Natural(n)) if n >= 0 else _error(  #98 (line in Coconut source)
        f"Value is below zero, but expected Natural: {n}"))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: _Natural :: TomlBiMap Natural AnyValue
_Natural: TomlBiMap[Natural, AnyValue] = _NaturalInteger.__andThen__(_Integer)  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)

#: _Word :: TomlBiMap Word AnyValue
_Word: TomlBiMap[Word64, AnyValue] = _BoundedInteger(Word64).__andThen__(_Integer)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: _Word8 :: TomlBiMap Word8 AnyValue
_Word8: TomlBiMap[Word8, AnyValue] = _BoundedInteger(Word8).__andThen__(_Integer)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: _Int :: TomlBiMap Int AnyValue
#: -- which has to fit in 64 bits
_Int: TomlBiMap[int, AnyValue] = (  #114 (line in Coconut source)
    _BoundedInteger(Int64).__andThen__(iso(int, ident)).__andThen__(_Integer))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _decoded(s: bytes) -> Either[TomlBiMapError, str]:  #119 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(s.decode)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #121 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Expected)  #121 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #121 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #121 (line in Coconut source)
            text = _coconut.unmatched  #121 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #121 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] is None):  #121 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[0]  #121 (line in Coconut source)
                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_0:  #121 (line in Coconut source)
            text = _coconut_match_set_name_text  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
        return _coconut_tail_call_of(Right)(text)  #122 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #123 (line in Coconut source)
                _coconut_match_set_name_e = _coconut.unmatched  #123 (line in Coconut source)
                e = _coconut.unmatched  #123 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #123 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #123 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #123 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_1[1]  #123 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_0:  #123 (line in Coconut source)
                e = _coconut_match_set_name_e  #123 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
            return _coconut_tail_call_of(_error)(str(e))  #124 (line in Coconut source)


    #: _ByteStringText :: TomlBiMap ByteString Text
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #120 (line in Coconut source)
                _coconut.match_already_handled()  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #119 (line in Coconut source)


_ByteStringText: TomlBiMap[bytes, str] = prism(str.encode, _decoded)  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: _ByteString :: TomlBiMap ByteString AnyValue
#: -- as text
_ByteString: TomlBiMap[bytes, AnyValue] = _ByteStringText.__andThen__(_Text)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

# (Haskell's lazy ones, and its String, are the same types here)
_LByteStringText = _ByteStringText  #135 (line in Coconut source)
_LByteString = _ByteString  #136 (line in Coconut source)
_StringText: TomlBiMap[str, str] = BiMap(Right, Right)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
_LTextText = _StringText  #138 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def _Array(element: TomlBiMap[_coconut_typevar_A_0, AnyValue]) -> TomlBiMap[T.List[_coconut_typevar_A_0], AnyValue]:  #141 (line in Coconut source)
    """
    _Array :: TomlBiMap a AnyValue -> TomlBiMap [a] AnyValue
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(BiMap)(  #145 (line in Coconut source)
        lambda xs: (bind)(asTypeOf(traverse(element.forward, list(xs)), Right([])),  #146 (line in Coconut source)
            (lambda vs: mapLeft(WrongValue, toMArray(vs)))),  #147 (line in Coconut source)
        lambda v: (  #149 (line in Coconut source)
            asTypeOf(traverse(element.backward, list(v.value)), Right([]))  #150 (line in Coconut source)
            if (isinstance)(v, Array)  #151 (line in Coconut source)
            else mapLeft(WrongValue, mkMatchError(TArray(), v))))  #152 (line in Coconut source)


#: _ByteStringArray :: TomlBiMap ByteString AnyValue
#: -- as an array of numbers
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Array)  #141 (line in Coconut source)


_ByteStringArray: TomlBiMap[bytes, AnyValue] = BiMap(  #159 (line in Coconut source)
    lambda bytes_: _Array(_Word8).forward(list(map(Word8, bytes_))),  #160 (line in Coconut source)
    lambda v: (fmap)(bytes, _Array(_Word8).backward(v)))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
_LByteStringArray = _ByteStringArray  #163 (line in Coconut source)

#: _NonEmptyList :: TomlBiMap (NonEmpty a) [a]
_NonEmptyList: TomlBiMap[NonEmpty[T.Any], T.List[T.Any]] = BiMap(  #166 (line in Coconut source)
    lambda xs: Right([xs.head, *xs.tail]),  #167 (line in Coconut source)
    lambda xs: Right(NonEmpty(xs[0], xs[1:])) if xs else _error(  #168 (line in Coconut source)
        "Empty array list, but expected NonEmpty"))  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def _NonEmpty(element: TomlBiMap[_coconut_typevar_A_1, AnyValue]) -> TomlBiMap[NonEmpty[_coconut_typevar_A_1], AnyValue]:  #174 (line in Coconut source)
    """
    _NonEmpty :: TomlBiMap a AnyValue -> TomlBiMap (NonEmpty a) AnyValue
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_NonEmptyList.__andThen__)(_Array(element))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_NonEmpty)  #174 (line in Coconut source)


def _sorted(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #181 (line in Coconut source)
    return sorted(xs)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #181 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def _Set(element: TomlBiMap[_coconut_typevar_A_2, AnyValue]) -> TomlBiMap[frozenset[_coconut_typevar_A_2], AnyValue]:  #184 (line in Coconut source)
    """
    _Set :: Ord a => TomlBiMap a AnyValue -> TomlBiMap (Set a) AnyValue
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(iso(_sorted, frozenset).__andThen__)(_Array(element))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Set)  #184 (line in Coconut source)


_HashSet = _Set  #191 (line in Coconut source)

#: _IntSet :: TomlBiMap IntSet AnyValue
_IntSet: TomlBiMap[frozenset[int], AnyValue] = _Set(_Int)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _Coerce(tp: T.Any, b: TomlBiMap[T.Any, AnyValue]) -> TomlBiMap[T.Any, AnyValue]:  #197 (line in Coconut source)
    """
    _Coerce :: Coercible a b => TomlBiMap a AnyValue -> TomlBiMap b AnyValue
    -- for a newtype, given first
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), tp).__andThen__)(b)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Coerce)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _ReadString(tp: T.Any) -> TomlBiMap[T.Any, str]:  #205 (line in Coconut source)
    """
    _ReadString :: (Show a, Read a) => TomlBiMap a String
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(BiMap)(_coconut_base_compose(show, (Right, 0, False)), lambda s: mapLeft(ArbitraryError, readEither(s, tp)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ReadString)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _Read(tp: T.Any) -> TomlBiMap[T.Any, AnyValue]:  #212 (line in Coconut source)
    """
    _Read :: (Show a, Read a) => TomlBiMap a AnyValue
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_ReadString(tp).__andThen__)(_Text)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Read)  #212 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def _TextBy(to: _coconut.typing.Callable[[_coconut_typevar_A_3], str], parse: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_3]]) -> TomlBiMap[_coconut_typevar_A_3, AnyValue]:  #219 (line in Coconut source)
    """
    _TextBy :: (a -> Text) -> (Text -> Either Text a) -> TomlBiMap a AnyValue
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(BiMap(_coconut_base_compose(to, (Right, 0, False)), lambda s: mapLeft(ArbitraryError, parse(s))).__andThen__)(_Text)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_TextBy)  #219 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def _Validate(  #226 (line in Coconut source)
    check: _coconut.typing.Callable[[_coconut_typevar_A_4], Either[str, _coconut_typevar_A_4]],  #227 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_4, AnyValue]  #228 (line in Coconut source)
    ) -> TomlBiMap[_coconut_typevar_A_4, AnyValue]:  #229 (line in Coconut source)
    """
    _Validate :: (a -> Either Text a) -> TomlBiMap a AnyValue -> TomlBiMap a AnyValue
    -- which has to pass a check when it's read
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(BiMap)(b.forward, lambda v: (bind)(b.backward(v), (lambda x: mapLeft(ArbitraryError, check(x)))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Validate)  #226 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _values(tp: T.Any) -> _coconut.typing.Iterable[T.Any]:  #237 (line in Coconut source)
    """Every value of an enumeration, which a union doesn't have to be made an Enum for."""  #238 (line in Coconut source)
    _coconut_where_variants_0 = getattr(tp, "__union_variants__", ())  #244 (line in Coconut source)


    if _coconut_where_variants_0:  #240 (line in Coconut source)
        return [variant() for variant in _coconut_where_variants_0]  #240 (line in Coconut source)
    return _coconut_tail_call_of(enumFromTo)(minBound(tp), maxBound(tp))  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #237 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _EnumBoundedText(tp: T.Any) -> TomlBiMap[T.Any, str]:  #247 (line in Coconut source)
    """
    _EnumBoundedText :: (Show a, Enum a, Bounded a) => TomlBiMap a Text
    -- the name of one of the constructors, none of which have fields
    """  #251 (line in Coconut source)
    _coconut_where_options_0 = {show(x): x for x in _values(tp)}  #256 (line in Coconut source)


    return _coconut_tail_call_of(BiMap)(_coconut_base_compose(show, (Right, 0, False)), lambda s: (  #252 (line in Coconut source)
        Right(_coconut_where_options_0[s]) if s in  #253 (line in Coconut source)
        _coconut_where_options_0 else _error(f"""Value is '{s}' but expected one of: {", ".join(_coconut_where_options_0)}""")))  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_EnumBoundedText)  #247 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _EnumBounded(tp: T.Any) -> TomlBiMap[T.Any, AnyValue]:  #259 (line in Coconut source)
    """
    _EnumBounded :: (Show a, Enum a, Bounded a) => TomlBiMap a AnyValue
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_EnumBoundedText(tp).__andThen__)(_Text)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_EnumBounded)  #259 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def _Hardcoded(x: _coconut_typevar_A_5) -> TomlBiMap[_coconut_typevar_A_5, _coconut_typevar_A_5]:  #266 (line in Coconut source)
    """
    _Hardcoded :: (Show a, Eq a) => a -> TomlBiMap a a
    -- a value that has to be this one
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(BiMap)(lambda _: Right(x), lambda y: (  #271 (line in Coconut source)
        Right(y) if y == x  #272 (line in Coconut source)
        else _error(  #273 (line in Coconut source)
            f"Value '{show(y)}' doesn't align with the hardcoded value '{show(x)}'")))  #274 (line in Coconut source)


#: _KeyText :: TomlBiMap Key Text
#: -- a name with one piece, whatever is in it (tomland's has quotes if it needs
#: --  them, and is parsed)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Hardcoded)  #266 (line in Coconut source)


_KeyText: TomlBiMap[Key, str] = BiMap(  #282 (line in Coconut source)
    lambda k: Right(k.unKey[0] if len(k.unKey) == 1 else prettyKey(k)), lambda s: Right(Key((s,))))  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals()  #282 (line in Coconut source)
    , _coconut.globals())  #283 (line in Coconut source)
_KeyString = _KeyText  #285 (line in Coconut source)

#: _KeyInt :: TomlBiMap Key Int
_KeyInt: TomlBiMap[Key, int] = _KeyText.__andThen__(  #288 (line in Coconut source)
    prism(show, lambda s: mapLeft(ArbitraryError, readEither(s, int))))  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)


#: _Left :: (Show l, Show r) => TomlBiMap (Either l r) l
_Left: TomlBiMap[Either[T.Any, T.Any], T.Any] = prism(  #294 (line in Coconut source)
    Left, lambda e: Right(e.x) if (isinstance)(e, Left) else wrongConstructor("Left", e))  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)

#: _Right :: (Show l, Show r) => TomlBiMap (Either l r) r
_Right: TomlBiMap[Either[T.Any, T.Any], T.Any] = prism(  #299 (line in Coconut source)
    Right, lambda e: Right(e.x) if (isinstance)(e, Right) else wrongConstructor("Right", e))  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)

#: _Just :: Show r => TomlBiMap (Maybe r) r
_Just: TomlBiMap[Maybe[T.Any], T.Any] = prism(  #304 (line in Coconut source)
    Just, lambda m: Right(m.x) if (isinstance)(m, Just) else wrongConstructor("Just", m))  #305 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)


__all__ = [  #309 (line in Coconut source)
    "_Array",  #310 (line in Coconut source)
    "_Bool",  #311 (line in Coconut source)
    "_Integer",  #312 (line in Coconut source)
    "_Double",  #313 (line in Coconut source)
    "_Text",  #314 (line in Coconut source)
    "_ZonedTime",  #315 (line in Coconut source)
    "_LocalTime",  #316 (line in Coconut source)
    "_Day",  #317 (line in Coconut source)
    "_TimeOfDay",  #318 (line in Coconut source)
    "_String",  #319 (line in Coconut source)
    "_LText",  #320 (line in Coconut source)
    "_Float",  #321 (line in Coconut source)
    "_BoundedInteger",  #322 (line in Coconut source)
    "_NaturalInteger",  #323 (line in Coconut source)
    "_Natural",  #324 (line in Coconut source)
    "_Word",  #325 (line in Coconut source)
    "_Word8",  #326 (line in Coconut source)
    "_Int",  #327 (line in Coconut source)
    "_ByteStringText",  #328 (line in Coconut source)
    "_ByteString",  #329 (line in Coconut source)
    "_LByteStringText",  #330 (line in Coconut source)
    "_LByteString",  #331 (line in Coconut source)
    "_StringText",  #332 (line in Coconut source)
    "_LTextText",  #333 (line in Coconut source)
    "_LByteStringArray",  #334 (line in Coconut source)
    "_ByteStringArray",  #335 (line in Coconut source)
    "_NonEmptyList",  #336 (line in Coconut source)
    "_NonEmpty",  #337 (line in Coconut source)
    "_Set",  #338 (line in Coconut source)
    "_HashSet",  #339 (line in Coconut source)
    "_IntSet",  #340 (line in Coconut source)
    "_Coerce",  #341 (line in Coconut source)
    "_ReadString",  #342 (line in Coconut source)
    "_Read",  #343 (line in Coconut source)
    "_TextBy",  #344 (line in Coconut source)
    "_Validate",  #345 (line in Coconut source)
    "_EnumBoundedText",  #346 (line in Coconut source)
    "_EnumBounded",  #347 (line in Coconut source)
    "_Hardcoded",  #348 (line in Coconut source)
    "_KeyText",  #349 (line in Coconut source)
    "_KeyString",  #350 (line in Coconut source)
    "_KeyInt",  #351 (line in Coconut source)
    "_Left",  #352 (line in Coconut source)
    "_Right",  #353 (line in Coconut source)
    "_Just"]  #354 (line in Coconut source)
