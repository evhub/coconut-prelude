#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28cf42c8

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Toml/Codec/Combinator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.Combinator (the tomland package): codecs for the parts of a
document. Many are named after what they decode, so import this (or Toml) with a
name:

    import prelude.Toml as Toml

    Toml.int("port")
    Toml.arrayOf(Toml._Text, "hosts")
    Toml.list(user_codec, "users")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import builtins as _builtins  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)
from prelude.Data.Monoid import All  #20 (line in Coconut source)
from prelude.Data.Monoid import Any  #20 (line in Coconut source)
from prelude.Data.Monoid import First  #20 (line in Coconut source)
from prelude.Data.Monoid import Last  #20 (line in Coconut source)
from prelude.Data.Monoid import Product  #20 (line in Coconut source)
from prelude.Data.Monoid import Sum  #20 (line in Coconut source)
from prelude.Data.Time import Day  #21 (line in Coconut source)
from prelude.Data.Time import LocalTime  #21 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #21 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #21 (line in Coconut source)
from prelude.Data.Word import Word64  #22 (line in Coconut source)
from prelude.Data.Word import Word8  #22 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #23 (line in Coconut source)
from prelude.Toml.Codec.BiMap import TomlBiMap  #24 (line in Coconut source)
from prelude.Toml.Codec.BiMap import TomlBiMapError  #24 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Array  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Bool  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ByteString  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ByteStringArray  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Day  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Double  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _EnumBounded  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Hardcoded  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Int  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _IntSet  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Integer  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _LocalTime  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Natural  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _NonEmpty  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Read  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Set  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Text  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _TextBy  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _TimeOfDay  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Validate  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Word  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Word8  #25 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ZonedTime  #25 (line in Coconut source)
from prelude.Toml.Codec.Code import execTomlCodec  #29 (line in Coconut source)
from prelude.Toml.Codec.Di import dimap  #30 (line in Coconut source)
from prelude.Toml.Codec.Di import dioptional  #30 (line in Coconut source)
from prelude.Toml.Codec.Di import diwrap  #30 (line in Coconut source)
from prelude.Toml.Codec.Error import BiMapError  #31 (line in Coconut source)
from prelude.Toml.Codec.Error import KeyNotFound  #31 (line in Coconut source)
from prelude.Toml.Codec.Error import TableArrayNotFound  #31 (line in Coconut source)
from prelude.Toml.Codec.Error import TableNotFound  #31 (line in Coconut source)
from prelude.Toml.Codec.Error import TomlDecodeError  #31 (line in Coconut source)
from prelude.Toml.Codec.Types import Codec  #34 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlCodec  #34 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlState  #34 (line in Coconut source)
from prelude.Toml.Codec.Types import _read  #34 (line in Coconut source)
from prelude.Toml.Codec.Types import _written  #34 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #35 (line in Coconut source)
from prelude.Toml.Type.Key import key as key_  #35 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyKey  #36 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookup  #37 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #38 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyVal  #38 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTable  #38 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTableArrays  #38 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #39 (line in Coconut source)
from prelude.Validation import Failure  #40 (line in Coconut source)
from prelude.Validation import Success  #40 (line in Coconut source)
from prelude.Validation import Validation  #40 (line in Coconut source)


#: Haskell's String -> Key instance
if TYPE_CHECKING:  #44 (line in Coconut source)
    _Name = _coconut.TypeAliasType("_Name", '_coconut.typing.Union[str, Key]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Name = _coconut_type_alias('_Name', '_coconut.typing.Union[str, Key]', _coconut.globals())  #44 (line in Coconut source)



# Values:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def match_(b: TomlBiMap[_coconut_typevar_A_0, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_0]:  #50 (line in Coconut source)
    """
    match :: TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #53 (line in Coconut source)
    _coconut_where_k_0 = key_(name)  #60 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #54 (line in Coconut source)
        lambda toml: maybe(  #55 (line in Coconut source)
            Failure([KeyNotFound(_coconut_where_k_0),]), lambda v: whenLeftBiMapError(_coconut_where_k_0, b.backward(v), Success), _at(((lambda _coconut_obj: _coconut_obj.tomlPairs) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlPairs")), _coconut_where_k_0, toml)),  #56 (line in Coconut source)
        lambda x: _writing(x, _coconut_where_k_0, b.forward(x)))  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #50 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _at(where_: _coconut.typing.Callable[[TOML], T.Mapping[Key, T.Any]], k: Key, toml: TOML) -> Maybe[T.Any]:  #63 (line in Coconut source)
    """
    What's at a name, in the table that it's in, going by the document as nested
    gives it, so that [a] and b = 1 are the same as a.b = 1.
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outer(k.unKey[:-1], toml), (lambda table: (  #68 (line in Coconut source)
        Just(xs[last]) if (last := Key(k.unKey[-1:])) in (xs := where_(table)) else nothing)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #63 (line in Coconut source)


def _outer(pieces: T.Tuple[str, ...], toml: TOML) -> Maybe[TOML]:  #73 (line in Coconut source)
    return reduce(lambda table, piece: (bind)(table, (lambda t: lookup(Key((piece,)), t.tomlTables))), pieces, Just(toml))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outer)  #73 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _writing(x: _coconut_typevar_A_1, k: Key, v: Either[TomlBiMapError, AnyValue]) -> TomlState[_coconut_typevar_A_1]:  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: _coconut_typevar_A_1, k: Key, v: Either[TomlBiMapError, AnyValue]) -> None:  #77 (line in Coconut source)
        if _coconut.isinstance(v, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(v, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #77 (line in Coconut source)
            pass  #77 (line in Coconut source)
        else:  #77 (line in Coconut source)
            _coconut.match_must_be_total(v)  #77 (line in Coconut source)

else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('3 x, k, v', {"k": 'Key', "v": 'Either[TomlBiMapError, AnyValue]'})  #78 (line in Coconut source)
    def _writing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #77 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
                k = _coconut_sentinel  #79 (line in Coconut source)
                v = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                k = _coconut_match_set_name_k  #79 (line in Coconut source)
                v = _coconut_match_set_name_v  #79 (line in Coconut source)

                return _coconut_tail_call_of(TomlState)(lambda toml: (Just(x), insertKeyVal(k, v, toml)))  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
            if _coconut_match_args_len == 3:  #80 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left):  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return _coconut_tail_call_of(TomlState.__empty__)()  #80 (line in Coconut source)



        if _coconut_match_check_0 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writing[A]:', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




if TYPE_CHECKING:  #83 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def whenLeftBiMapError(name: Key, e: Either[TomlBiMapError, _coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]]) -> Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]:  #83 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(name: Key, e: Either[TomlBiMapError, _coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]]) -> None:  #83 (line in Coconut source)
        if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #83 (line in Coconut source)
            pass  #83 (line in Coconut source)
        else:  #83 (line in Coconut source)
            _coconut.match_must_be_total(e)  #83 (line in Coconut source)

else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('2 name, e, func', {"name": 'Key'})  #86 (line in Coconut source)
    def whenLeftBiMapError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #90 (line in Coconut source)
                name = _coconut_sentinel  #90 (line in Coconut source)
                e = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_5[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                name = _coconut_match_set_name_name  #90 (line in Coconut source)
                e = _coconut_match_set_name_e  #90 (line in Coconut source)

                return _coconut_tail_call_of(Failure)([BiMapError(name, e),])  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
                func = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #91 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right):  #91 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #91 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                func = _coconut_match_set_name_func  #91 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #91 (line in Coconut source)



        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenLeftBiMapError[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def bool(name: _Name) -> TomlCodec[_builtins.bool]:  #94 (line in Coconut source)
    """
    bool :: Key -> TomlCodec Bool
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Bool, name)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def integer(name: _Name) -> TomlCodec[_builtins.int]:  #101 (line in Coconut source)
    """
    integer :: Key -> TomlCodec Integer
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Integer, name)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def int(name: _Name) -> TomlCodec[_builtins.int]:  #108 (line in Coconut source)
    """
    int :: Key -> TomlCodec Int
    -- which has to fit in 64 bits
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Int, name)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def natural(name: _Name) -> TomlCodec[Natural]:  #116 (line in Coconut source)
    """
    natural :: Key -> TomlCodec Natural
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Natural, name)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natural)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def word(name: _Name) -> TomlCodec[Word64]:  #123 (line in Coconut source)
    """
    word :: Key -> TomlCodec Word
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word, name)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def word8(name: _Name) -> TomlCodec[Word8]:  #130 (line in Coconut source)
    """
    word8 :: Key -> TomlCodec Word8
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word8, name)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word8)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def double(name: _Name) -> TomlCodec[_builtins.float]:  #137 (line in Coconut source)
    """
    double :: Key -> TomlCodec Double
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Double, name)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def text(name: _Name) -> TomlCodec[_builtins.str]:  #144 (line in Coconut source)
    """
    text :: Key -> TomlCodec Text
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Text, name)  #148 (line in Coconut source)


# (these are the same types in Python)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #144 (line in Coconut source)


float = double  #152 (line in Coconut source)
string = lazyText = text  #153 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def byteString(name: _Name) -> TomlCodec[_builtins.bytes]:  #156 (line in Coconut source)
    """
    byteString :: Key -> TomlCodec ByteString
    -- as text
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteString, name)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def byteStringArray(name: _Name) -> TomlCodec[_builtins.bytes]:  #164 (line in Coconut source)
    """
    byteStringArray :: Key -> TomlCodec ByteString
    -- as an array of numbers
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteStringArray, name)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringArray)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def zonedTime(name: _Name) -> TomlCodec[ZonedTime]:  #172 (line in Coconut source)
    """
    zonedTime :: Key -> TomlCodec ZonedTime
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ZonedTime, name)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTime)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def localTime(name: _Name) -> TomlCodec[LocalTime]:  #179 (line in Coconut source)
    """
    localTime :: Key -> TomlCodec LocalTime
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_LocalTime, name)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTime)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def day(name: _Name) -> TomlCodec[Day]:  #186 (line in Coconut source)
    """
    day :: Key -> TomlCodec Day
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Day, name)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(day)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def timeOfDay(name: _Name) -> TomlCodec[TimeOfDay]:  #193 (line in Coconut source)
    """
    timeOfDay :: Key -> TomlCodec TimeOfDay
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TimeOfDay, name)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDay)  #193 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def textBy(to: _coconut.typing.Callable[[_coconut_typevar_A_3], _builtins.str], parse: _coconut.typing.Callable[[_builtins.str], Either[_builtins.str, _coconut_typevar_A_3]], name: _Name) -> TomlCodec[_coconut_typevar_A_3]:  #200 (line in Coconut source)
    """
    textBy :: (a -> Text) -> (Text -> Either Text a) -> Key -> TomlCodec a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TextBy(to, parse), name)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBy)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def read(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #207 (line in Coconut source)
    """
    read :: (Show a, Read a) => Key -> TomlCodec a
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Read(tp), name)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def enumBounded(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #214 (line in Coconut source)
    """
    enumBounded :: (Bounded a, Enum a, Show a) => Key -> TomlCodec a
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_EnumBounded(tp), name)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #214 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def hardcoded(x: _coconut_typevar_A_4, b: TomlBiMap[_coconut_typevar_A_4, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_4]:  #221 (line in Coconut source)
    """
    hardcoded :: (Show a, Eq a) => a -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Hardcoded(x).__andThen__(b), name)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hardcoded)  #221 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def validate(check: _coconut.typing.Callable[[_coconut_typevar_A_5], Either[_builtins.str, _coconut_typevar_A_5]], b: TomlBiMap[_coconut_typevar_A_5, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_5]:  #228 (line in Coconut source)
    """
    validate :: (a -> Either Text a) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Validate(check, b), name)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #228 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def validateIf(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], _builtins.bool], b: TomlBiMap[_coconut_typevar_A_6, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_6]:  #235 (line in Coconut source)
    """
    validateIf :: (a -> Bool) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #238 (line in Coconut source)
    _coconut_where_message_0 = f"Value does not pass the validation for key: {prettyKey(key_(name))}"  #240 (line in Coconut source)


# Arrays:


    return _coconut_tail_call_of(validate)(lambda x: Right(x) if pred(x) else Left(_coconut_where_message_0), b, name)  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateIf)  #235 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def arrayOf(b: TomlBiMap[_coconut_typevar_A_7, AnyValue], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_7]]:  #246 (line in Coconut source)
    """
    arrayOf :: TomlBiMap a AnyValue -> Key -> TomlCodec [a]
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Array(b), name)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayOf)  #246 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def arrayNonEmptyOf(b: TomlBiMap[_coconut_typevar_A_8, AnyValue], name: _Name) -> TomlCodec[NonEmpty[_coconut_typevar_A_8]]:  #253 (line in Coconut source)
    """
    arrayNonEmptyOf :: TomlBiMap a AnyValue -> Key -> TomlCodec (NonEmpty a)
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_NonEmpty(b), name)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayNonEmptyOf)  #253 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def arraySetOf(b: TomlBiMap[_coconut_typevar_A_9, AnyValue], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_9]]:  #260 (line in Coconut source)
    """
    arraySetOf :: Ord a => TomlBiMap a AnyValue -> Key -> TomlCodec (Set a)
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Set(b), name)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arraySetOf)  #260 (line in Coconut source)


arrayHashSetOf = arraySetOf  #267 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def arrayIntSet(name: _Name) -> TomlCodec[frozenset[_builtins.int]]:  #270 (line in Coconut source)
    """
    arrayIntSet :: Key -> TomlCodec IntSet
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_IntSet, name)  #274 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayIntSet)  #270 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def table(codec: TomlCodec[_coconut_typevar_A_10], name: _Name) -> TomlCodec[_coconut_typevar_A_10]:  #280 (line in Coconut source)
    """
    table :: TomlCodec a -> Key -> TomlCodec a
    """  #283 (line in Coconut source)
    _coconut_where_k_1 = key_(name)  #290 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #284 (line in Coconut source)
        lambda toml: maybe(  #285 (line in Coconut source)
            T.cast(T.Any, Failure([TableNotFound(_coconut_where_k_1),])), _coconut_partial(handleTableErrors, codec, _coconut_where_k_1), _outer(_coconut_where_k_1.unKey, toml)),  #286 (line in Coconut source)
        lambda x: _in_table(_coconut_where_k_1, _written(codec, x)))  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #280 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def _in_table(k: Key, contents: TomlState[_coconut_typevar_A_11]) -> TomlState[_coconut_typevar_A_11]:  #293 (line in Coconut source)
    """Adds something to the table with this name, or to a new one."""  #294 (line in Coconut source)

    def added(toml: TOML) -> (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11], TOML]):  #296 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_new_0 = contents.unTomlState(maybe(TOML(), ident, lookup(k, toml.tomlTables)))  #298 (line in Coconut source)

        return (_coconut_where_x_0, insertTable(k, _coconut_where_new_0, toml))  #297 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"TOML": lambda: TOML, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11})  #296 (line in Coconut source)


    return _coconut_tail_call_of(TomlState)(added)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_table)  #293 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def handleTableErrors(codec: TomlCodec[_coconut_typevar_A_12], name: Key, toml: TOML) -> Validation[T.List[TomlDecodeError], _coconut_typevar_A_12]:  #303 (line in Coconut source)
    """
    handleTableErrors :: TomlCodec a -> Key -> TOML -> Validation [TomlDecodeError] a
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_read(codec, toml).__bimap__)(_coconut_partial(mapTableErrors, name), ident)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleTableErrors)  #303 (line in Coconut source)


def mapTableErrors(name: Key, errors: _coconut.typing.Iterable[TomlDecodeError]) -> T.List[TomlDecodeError]:  #310 (line in Coconut source)
    """
    mapTableErrors :: Key -> [TomlDecodeError] -> [TomlDecodeError]
    -- with the name of the table that they're in
    """  #314 (line in Coconut source)
    return [_in(name, e) for e in errors]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTableErrors)  #310 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def _in(name: Key, e: TomlDecodeError) -> TomlDecodeError:  #318 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('0 name, e', {"name": 'Key', "e": 'TomlDecodeError', "return": 'TomlDecodeError'})  #319 (line in Coconut source)
    def _in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #318 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        if not _coconut_match_check_2:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #320 (line in Coconut source)
                name = _coconut_sentinel  #320 (line in Coconut source)
                k = _coconut_sentinel  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, KeyNotFound):  #320 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, KeyNotFound, 'KeyNotFound', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_10[0]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_2 = True  #320 (line in Coconut source)
            if _coconut_match_check_2:  #320 (line in Coconut source)
                name = _coconut_match_set_name_name  #320 (line in Coconut source)
                k = _coconut_match_set_name_k  #320 (line in Coconut source)

                return _coconut_tail_call_of(KeyNotFound)(name.__mappend__(k))  #320 (line in Coconut source)

        if not _coconut_match_check_2:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #321 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #321 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #321 (line in Coconut source)
                name = _coconut_sentinel  #321 (line in Coconut source)
                k = _coconut_sentinel  #321 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #321 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TableNotFound):  #321 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TableNotFound, 'TableNotFound', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_12[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)
                name = _coconut_match_set_name_name  #321 (line in Coconut source)
                k = _coconut_match_set_name_k  #321 (line in Coconut source)

                return _coconut_tail_call_of(TableNotFound)(name.__mappend__(k))  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #322 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #322 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #322 (line in Coconut source)
                name = _coconut_sentinel  #322 (line in Coconut source)
                k = _coconut_sentinel  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, TableArrayNotFound):  #322 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, TableArrayNotFound, 'TableArrayNotFound', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_2 = True  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)
                name = _coconut_match_set_name_name  #322 (line in Coconut source)
                k = _coconut_match_set_name_k  #322 (line in Coconut source)

                return _coconut_tail_call_of(TableArrayNotFound)(name.__mappend__(k))  #322 (line in Coconut source)

        if not _coconut_match_check_2:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #323 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #323 (line in Coconut source)
                e = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #323 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_15  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_2 = True  #323 (line in Coconut source)
            if _coconut_match_check_2:  #323 (line in Coconut source)
                e = _coconut_match_set_name_e  #323 (line in Coconut source)

                return e  #323 (line in Coconut source)



        if _coconut_match_check_2 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in:', _coconut_match_args, _coconut_match_kwargs)  #318 (line in Coconut source)




@_coconut_tco  #326 (line in Coconut source)
def _add_tables(k: Key, tables: T.Tuple[TOML, ...], toml: TOML) -> TOML:  #326 (line in Coconut source)
    if tables:  #327 (line in Coconut source)
        return _coconut_tail_call_of(insertTableArrays)(k, (*toml.tomlTableArrays.get(k, ()), *tables), toml)  #327 (line in Coconut source)
    return toml  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_tables)  #326 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def nonEmpty(codec: TomlCodec[_coconut_typevar_A_13], name: _Name) -> TomlCodec[NonEmpty[_coconut_typevar_A_13]]:  #330 (line in Coconut source)
    """
    nonEmpty :: TomlCodec a -> Key -> TomlCodec (NonEmpty a)
    -- an array of tables
    """  #334 (line in Coconut source)
    _coconut_where_k_2 = key_(name)  #342 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #335 (line in Coconut source)
        lambda toml: (  #336 (line in Coconut source)
            _tables(codec, _coconut_where_k_2, toml).__fmap__(lambda xs: NonEmpty(xs[0], xs[1:])) if _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), _coconut_where_k_2, toml) != nothing  #337 (line in Coconut source)
            else Failure([TableArrayNotFound(_coconut_where_k_2),])),  #338 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (Just(xs), _add_tables(_coconut_where_k_2, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #330 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def _tables(codec: TomlCodec[_coconut_typevar_A_14], k: Key, toml: TOML) -> Validation[T.List[TomlDecodeError], T.List[_coconut_typevar_A_14]]:  #345 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(handleTableErrors, codec, k), [*maybe((), ident, _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), k, toml)),]), Success([]))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables)  #345 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def list(codec: TomlCodec[_coconut_typevar_A_15], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_15]]:  #349 (line in Coconut source)
    """
    list :: TomlCodec a -> Key -> TomlCodec [a]
    -- an array of tables, which isn't there if the list is empty
    """  #353 (line in Coconut source)
    _coconut_where_k_3 = key_(name)  #358 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #354 (line in Coconut source)
        lambda toml: _tables(codec, _coconut_where_k_3, toml),  #355 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (Just(xs), _add_tables(_coconut_where_k_3, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #349 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def set(codec: TomlCodec[_coconut_typevar_A_16], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_16]]:  #361 (line in Coconut source)
    """
    set :: Ord a => TomlCodec a -> Key -> TomlCodec (Set a)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda xs: sorted(T.cast(T.Any, xs)), frozenset, list(codec, name))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #361 (line in Coconut source)


hashSet = intSet = set  #368 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def map(keyCodec: TomlCodec[_coconut_typevar_K_0], valCodec: TomlCodec[_coconut_typevar_V_0], name: _Name) -> TomlCodec[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #371 (line in Coconut source)
    """
    map :: Ord k => TomlCodec k -> TomlCodec v -> Key -> TomlCodec (Map k v)
    -- an array of tables, each with a key and a value in it
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda m: [*m.items(),], frozendict, list(pair(keyCodec, valCodec), name))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #371 (line in Coconut source)


hashMap = intMap = map  #379 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def tableMap(keys: TomlBiMap[Key, _coconut_typevar_K_1], valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_1]], name: _Name) -> TomlCodec[T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #382 (line in Coconut source)
    """
    tableMap :: Ord k => TomlBiMap Key k -> (Key -> TomlCodec v) -> Key -> TomlCodec (Map k v)
    -- a table whose names are the keys: tableMap(_KeyText, text, "colors")
    """  #386 (line in Coconut source)
    _coconut_where_k_4 = key_(name)  #391 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #387 (line in Coconut source)
        lambda toml: maybe(T.cast(T.Any, Success(frozendict())), _coconut_partial(_table_map, keys, valCodec), _outer(_coconut_where_k_4.unKey, toml)),  #388 (line in Coconut source)
        lambda m: _in_table(_coconut_where_k_4, TomlState(lambda toml: reduce(_coconut_partial(_map_entry, keys, valCodec), m.items(), (Just(m), toml)))))  #389 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableMap)  #382 (line in Coconut source)


tableHashMap = tableIntMap = tableMap  #394 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #397 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def _table_map(  #397 (line in Coconut source)
    keys: TomlBiMap[Key, _coconut_typevar_K_2], valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_2]], toml: TOML  #398 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]]:  #399 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf(  #400 (line in Coconut source)
        traverse(  #401 (line in Coconut source)
            lambda k: whenLeftBiMapError(k, keys.forward(k), lambda x: _read(valCodec(k), toml).__fmap__(lambda y: (x, y))),  #402 (line in Coconut source)
            [*toml.tomlPairs, *(Key((piece,)) for piece in toml.tomlTables), *toml.tomlTableArrays]),  #403 (line in Coconut source)
        Success([])  #405 (line in Coconut source)
        ).__fmap__)(frozendict)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_map)  #397 (line in Coconut source)


def _map_entry(  #409 (line in Coconut source)
    keys: TomlBiMap[Key, T.Any], valCodec: _coconut.typing.Callable[[Key], TomlCodec[T.Any]], done: (_coconut.typing.Tuple[T.Any, TOML]), entry: (_coconut.typing.Tuple[T.Any, T.Any])) -> (  #410 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, TOML]):  #411 (line in Coconut source)
    _coconut_case_match_to_0 = keys.backward(entry[0])  #412 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #413 (line in Coconut source)
    if TYPE_CHECKING:  #413 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #413 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_sentinel  #413 (line in Coconut source)
        k = _coconut_sentinel  #413 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #413 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #413 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_16[0]  #413 (line in Coconut source)
            _coconut_case_match_check_0 = True  #413 (line in Coconut source)
    if _coconut_case_match_check_0:  #413 (line in Coconut source)
        k = _coconut_match_set_name_k  #413 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #413 (line in Coconut source)
        return (done[0], _written(valCodec(k), entry[1]).unTomlState(done[1])[1])  #413 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #414 (line in Coconut source)
        if TYPE_CHECKING:  #414 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #414 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #414 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #414 (line in Coconut source)
                _coconut_case_match_check_0 = True  #414 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #414 (line in Coconut source)
            return (nothing, done[1])  #414 (line in Coconut source)


# Tuples:


    if _coconut_case_match_check_0 is False:  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #412 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #412 (line in Coconut source)
                _coconut.match_already_handled()  #412 (line in Coconut source)
            else:  #412 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #412 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #412 (line in Coconut source)

    raise _coconut_MatchError('match keys.backward(entry[0]):', _coconut_case_match_to_0)  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_entry)  #409 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #420 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def pair(codec1: TomlCodec[_coconut_typevar_A_17], codec2: TomlCodec[_coconut_typevar_B_1]) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_B_1])]:  #420 (line in Coconut source)
    """
    pair :: TomlCodec a -> TomlCodec b -> TomlCodec (a, b)
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #420 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def triple(codec1: TomlCodec[_coconut_typevar_A_18], codec2: TomlCodec[_coconut_typevar_B_2], codec3: TomlCodec[_coconut_typevar_C_0]) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_18, _coconut_typevar_B_2, _coconut_typevar_C_0])]:  #427 (line in Coconut source)
    """
    triple :: TomlCodec a -> TomlCodec b -> TomlCodec c -> TomlCodec (a, b, c)
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2, codec3))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triple)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def _each(codecs: _coconut.typing.Sequence[T.Any]) -> TomlCodec[T.Any]:  #434 (line in Coconut source)
    """A tuple, each of whose elements has its own codec."""  #435 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #436 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda c: _read(c, toml), [*codecs,]), Success([])).__fmap__(tuple),  #437 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (  #438 (line in Coconut source)
            Just(xs), reduce(lambda t, item: _written(item[0], item[1]).unTomlState(t)[1], zip(codecs, xs), toml))))  #439 (line in Coconut source)


# Monoids, which are mempty if they aren't there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #434 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _monoid(tp: T.Any, codec: TomlCodec[T.Any]) -> TomlCodec[T.Any]:  #447 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: Just(x.unwrap()), _coconut_partial(maybe, tp.__mempty__(), tp), dioptional(codec))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monoid)  #447 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def all(name: _Name) -> TomlCodec[All]:  #451 (line in Coconut source)
    """
    all :: Key -> TomlCodec All
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(All, bool(name))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #451 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def any(name: _Name) -> TomlCodec[Any]:  #458 (line in Coconut source)
    """
    any :: Key -> TomlCodec Any
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Any, bool(name))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def sum(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Sum]:  #465 (line in Coconut source)
    """
    sum :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Sum a)
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Sum, codec(name))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def product(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Product]:  #472 (line in Coconut source)
    """
    product :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Product a)
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Product, codec(name))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #472 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def first(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[First]:  #479 (line in Coconut source)
    """
    first :: (Key -> TomlCodec a) -> Key -> TomlCodec (First a)
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(First, dioptional(codec(name)))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def last(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Last]:  #486 (line in Coconut source)
    """
    last :: (Key -> TomlCodec a) -> Key -> TomlCodec (Last a)
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(Last, dioptional(codec(name)))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #486 (line in Coconut source)


__all__ = [  #493 (line in Coconut source)
    "match_",  #494 (line in Coconut source)
    "whenLeftBiMapError",  #495 (line in Coconut source)
    "bool",  #496 (line in Coconut source)
    "integer",  #497 (line in Coconut source)
    "int",  #498 (line in Coconut source)
    "natural",  #499 (line in Coconut source)
    "word",  #500 (line in Coconut source)
    "word8",  #501 (line in Coconut source)
    "double",  #502 (line in Coconut source)
    "text",  #503 (line in Coconut source)
    "float",  #504 (line in Coconut source)
    "string",  #505 (line in Coconut source)
    "byteString",  #506 (line in Coconut source)
    "byteStringArray",  #507 (line in Coconut source)
    "zonedTime",  #508 (line in Coconut source)
    "localTime",  #509 (line in Coconut source)
    "day",  #510 (line in Coconut source)
    "timeOfDay",  #511 (line in Coconut source)
    "textBy",  #512 (line in Coconut source)
    "read",  #513 (line in Coconut source)
    "enumBounded",  #514 (line in Coconut source)
    "hardcoded",  #515 (line in Coconut source)
    "validate",  #516 (line in Coconut source)
    "validateIf",  #517 (line in Coconut source)
    "arrayOf",  #518 (line in Coconut source)
    "arrayNonEmptyOf",  #519 (line in Coconut source)
    "arraySetOf",  #520 (line in Coconut source)
    "arrayHashSetOf",  #521 (line in Coconut source)
    "arrayIntSet",  #522 (line in Coconut source)
    "table",  #523 (line in Coconut source)
    "handleTableErrors",  #524 (line in Coconut source)
    "mapTableErrors",  #525 (line in Coconut source)
    "nonEmpty",  #526 (line in Coconut source)
    "list",  #527 (line in Coconut source)
    "set",  #528 (line in Coconut source)
    "hashSet",  #529 (line in Coconut source)
    "map",  #530 (line in Coconut source)
    "hashMap",  #531 (line in Coconut source)
    "tableMap",  #532 (line in Coconut source)
    "tableHashMap",  #533 (line in Coconut source)
    "pair",  #534 (line in Coconut source)
    "triple",  #535 (line in Coconut source)
    "all",  #536 (line in Coconut source)
    "any",  #537 (line in Coconut source)
    "sum",  #538 (line in Coconut source)
    "product",  #539 (line in Coconut source)
    "first",  #540 (line in Coconut source)
    "last"]  #541 (line in Coconut source)
