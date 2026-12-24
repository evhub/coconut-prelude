#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb387dd2a

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Toml.Codec.Code import execTomlCodec  #50 (line in Coconut source)
from prelude.Toml.Codec.Di import dimap  #51 (line in Coconut source)
from prelude.Toml.Codec.Di import dioptional  #51 (line in Coconut source)
from prelude.Toml.Codec.Di import diwrap  #51 (line in Coconut source)
from prelude.Toml.Codec.Error import BiMapError  #52 (line in Coconut source)
from prelude.Toml.Codec.Error import KeyNotFound  #52 (line in Coconut source)
from prelude.Toml.Codec.Error import TableArrayNotFound  #52 (line in Coconut source)
from prelude.Toml.Codec.Error import TableNotFound  #52 (line in Coconut source)
from prelude.Toml.Codec.Error import TomlDecodeError  #52 (line in Coconut source)
from prelude.Toml.Codec.Types import Codec  #55 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlCodec  #55 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlState  #55 (line in Coconut source)
from prelude.Toml.Codec.Types import _read  #55 (line in Coconut source)
from prelude.Toml.Codec.Types import _written  #55 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #56 (line in Coconut source)
from prelude.Toml.Type.Key import key as key_  #56 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyKey  #57 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookup  #58 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #59 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyVal  #59 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTable  #59 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTableArrays  #59 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #60 (line in Coconut source)
from prelude.Validation import Failure  #61 (line in Coconut source)
from prelude.Validation import Success  #61 (line in Coconut source)
from prelude.Validation import Validation  #61 (line in Coconut source)


#: Haskell's String -> Key instance
if TYPE_CHECKING:  #65 (line in Coconut source)
    _Name = _coconut.TypeAliasType("_Name", '_coconut.typing.Union[str, Key]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _Name = _coconut_type_alias('_Name', '_coconut.typing.Union[str, Key]', _coconut.globals())  #65 (line in Coconut source)



# Values:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def match_(b: TomlBiMap[_coconut_typevar_A_0, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_0]:  #71 (line in Coconut source)
    """
    match :: TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #74 (line in Coconut source)
    _coconut_where_k_0 = key_(name)  #81 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #75 (line in Coconut source)
        lambda toml: maybe(  #76 (line in Coconut source)
            Failure([KeyNotFound(_coconut_where_k_0),]), lambda v: whenLeftBiMapError(_coconut_where_k_0, b.backward(v), Success), _at(((lambda _coconut_obj: _coconut_obj.tomlPairs) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlPairs")), _coconut_where_k_0, toml)),  #77 (line in Coconut source)
        lambda x: _writing(x, _coconut_where_k_0, b.forward(x)))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #71 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _at(where_: _coconut.typing.Callable[[TOML], T.Mapping[Key, T.Any]], k: Key, toml: TOML) -> Maybe[T.Any]:  #84 (line in Coconut source)
    """
    What's at a name, in the table that it's in, going by the document as nested
    gives it, so that [a] and b = 1 are the same as a.b = 1.
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outer(k.unKey[:-1], toml), (lambda table: (  #89 (line in Coconut source)
        Just(xs[last])  #90 (line in Coconut source)
        if (last := Key(k.unKey[-1:])) in (xs := where_(table))  #91 (line in Coconut source)
        else nothing)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #84 (line in Coconut source)


def _outer(pieces: T.Tuple[str, ...], toml: TOML) -> Maybe[TOML]:  #96 (line in Coconut source)
    return reduce(  #97 (line in Coconut source)
        lambda table, piece: (bind)(table, (lambda t: lookup(Key((piece,)), t.tomlTables))),  #98 (line in Coconut source)
        pieces,  #99 (line in Coconut source)
        Just(toml))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outer)  #96 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _writing(x: _coconut_typevar_A_1, k: Key, v: Either[TomlBiMapError, AnyValue]) -> TomlState[_coconut_typevar_A_1]:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(v, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(v, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(v)  #104 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(v, Right):  #106 (line in Coconut source)
            _coconut_case_v_0 = _coconut.fields_of(Right)(v)[0]  #106 (line in Coconut source)
            return TomlState(lambda toml: (Just(x), insertKeyVal(k, _coconut_case_v_0, toml)))  #106 (line in Coconut source)
        if _coconut.isinstance(v, Left):  #107 (line in Coconut source)
            return TomlState.__empty__()  #107 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('3 x, k, v', {"k": 'Key', "v": 'Either[TomlBiMapError, AnyValue]'})  #105 (line in Coconut source)
    def _writing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right):  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                k = _coconut_match_set_name_k  #106 (line in Coconut source)
                v = _coconut_match_set_name_v  #106 (line in Coconut source)

                return _coconut_tail_call_of(TomlState)(lambda toml: (Just(x), insertKeyVal(k, v, toml)))  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 3:  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left):  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return _coconut_tail_call_of(TomlState.__empty__)()  #107 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writing[A]:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #110 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def whenLeftBiMapError(name: Key, e: Either[TomlBiMapError, _coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]]) -> Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]:  #110 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(e)  #110 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #119 (line in Coconut source)
            _coconut_case_e_0 = _coconut.fields_of(Left)(e)[0]  #119 (line in Coconut source)
            return Failure([BiMapError(name, _coconut_case_e_0),])  #119 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #120 (line in Coconut source)
            x = _coconut.fields_of(Right)(e)[0]  #120 (line in Coconut source)
            return func(x)  #120 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('2 name, e, func', {"name": 'Key'})  #113 (line in Coconut source)
    def whenLeftBiMapError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #110 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #119 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_5[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)
                e = _coconut_match_set_name_e  #119 (line in Coconut source)

                return _coconut_tail_call_of(Failure)([BiMapError(name, e),])  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #120 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right):  #120 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #120 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                func = _coconut_match_set_name_func  #120 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #120 (line in Coconut source)



        if _coconut_match_check_1 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenLeftBiMapError[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




@_coconut_tco  #123 (line in Coconut source)
def bool(name: _Name) -> TomlCodec[_builtins.bool]:  #123 (line in Coconut source)
    """
    bool :: Key -> TomlCodec Bool
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Bool, name)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def integer(name: _Name) -> TomlCodec[_builtins.int]:  #130 (line in Coconut source)
    """
    integer :: Key -> TomlCodec Integer
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Integer, name)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def int(name: _Name) -> TomlCodec[_builtins.int]:  #137 (line in Coconut source)
    """
    int :: Key -> TomlCodec Int
    -- which has to fit in 64 bits
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Int, name)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def natural(name: _Name) -> TomlCodec[Natural]:  #145 (line in Coconut source)
    """
    natural :: Key -> TomlCodec Natural
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Natural, name)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natural)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def word(name: _Name) -> TomlCodec[Word64]:  #152 (line in Coconut source)
    """
    word :: Key -> TomlCodec Word
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word, name)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def word8(name: _Name) -> TomlCodec[Word8]:  #159 (line in Coconut source)
    """
    word8 :: Key -> TomlCodec Word8
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word8, name)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word8)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def double(name: _Name) -> TomlCodec[_builtins.float]:  #166 (line in Coconut source)
    """
    double :: Key -> TomlCodec Double
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Double, name)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def text(name: _Name) -> TomlCodec[_builtins.str]:  #173 (line in Coconut source)
    """
    text :: Key -> TomlCodec Text
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Text, name)  #177 (line in Coconut source)


# (these are the same types in Python)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #173 (line in Coconut source)


float = double  #181 (line in Coconut source)
string = lazyText = text  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def byteString(name: _Name) -> TomlCodec[_builtins.bytes]:  #185 (line in Coconut source)
    """
    byteString :: Key -> TomlCodec ByteString
    -- as text
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteString, name)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def byteStringArray(name: _Name) -> TomlCodec[_builtins.bytes]:  #193 (line in Coconut source)
    """
    byteStringArray :: Key -> TomlCodec ByteString
    -- as an array of numbers
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteStringArray, name)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringArray)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def zonedTime(name: _Name) -> TomlCodec[ZonedTime]:  #201 (line in Coconut source)
    """
    zonedTime :: Key -> TomlCodec ZonedTime
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ZonedTime, name)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTime)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def localTime(name: _Name) -> TomlCodec[LocalTime]:  #208 (line in Coconut source)
    """
    localTime :: Key -> TomlCodec LocalTime
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_LocalTime, name)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTime)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def day(name: _Name) -> TomlCodec[Day]:  #215 (line in Coconut source)
    """
    day :: Key -> TomlCodec Day
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Day, name)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(day)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def timeOfDay(name: _Name) -> TomlCodec[TimeOfDay]:  #222 (line in Coconut source)
    """
    timeOfDay :: Key -> TomlCodec TimeOfDay
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TimeOfDay, name)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDay)  #222 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def textBy(  #229 (line in Coconut source)
    to: _coconut.typing.Callable[[_coconut_typevar_A_3], _builtins.str],  #230 (line in Coconut source)
    parse: _coconut.typing.Callable[[_builtins.str], Either[_builtins.str, _coconut_typevar_A_3]],  #231 (line in Coconut source)
    name: _Name  #232 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_3]:  #233 (line in Coconut source)
    """
    textBy :: (a -> Text) -> (Text -> Either Text a) -> Key -> TomlCodec a
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TextBy(to, parse), name)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBy)  #229 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def read(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #240 (line in Coconut source)
    """
    read :: (Show a, Read a) => Key -> TomlCodec a
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Read(tp), name)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def enumBounded(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #247 (line in Coconut source)
    """
    enumBounded :: (Bounded a, Enum a, Show a) => Key -> TomlCodec a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_EnumBounded(tp), name)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #247 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def hardcoded(x: _coconut_typevar_A_4, b: TomlBiMap[_coconut_typevar_A_4, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_4]:  #254 (line in Coconut source)
    """
    hardcoded :: (Show a, Eq a) => a -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Hardcoded(x).__andThen__(b), name)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hardcoded)  #254 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def validate(  #261 (line in Coconut source)
    check: _coconut.typing.Callable[[_coconut_typevar_A_5], Either[_builtins.str, _coconut_typevar_A_5]],  #262 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_5, AnyValue],  #263 (line in Coconut source)
    name: _Name  #264 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_5]:  #265 (line in Coconut source)
    """
    validate :: (a -> Either Text a) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Validate(check, b), name)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #261 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def validateIf(  #272 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_6], _builtins.bool],  #273 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_6, AnyValue],  #274 (line in Coconut source)
    name: _Name  #275 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_6]:  #276 (line in Coconut source)
    """
    validateIf :: (a -> Bool) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #279 (line in Coconut source)
    _coconut_where_message_0 = f"Value does not pass the validation for key: {prettyKey(key_(name))}"  #281 (line in Coconut source)


# Arrays:


    return _coconut_tail_call_of(validate)(lambda x: Right(x) if pred(x) else Left(_coconut_where_message_0), b, name)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateIf)  #272 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def arrayOf(b: TomlBiMap[_coconut_typevar_A_7, AnyValue], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_7]]:  #287 (line in Coconut source)
    """
    arrayOf :: TomlBiMap a AnyValue -> Key -> TomlCodec [a]
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Array(b), name)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayOf)  #287 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def arrayNonEmptyOf(  #294 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_8, AnyValue],  #295 (line in Coconut source)
    name: _Name  #296 (line in Coconut source)
    ) -> TomlCodec[NonEmpty[_coconut_typevar_A_8]]:  #297 (line in Coconut source)
    """
    arrayNonEmptyOf :: TomlBiMap a AnyValue -> Key -> TomlCodec (NonEmpty a)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_NonEmpty(b), name)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayNonEmptyOf)  #294 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def arraySetOf(b: TomlBiMap[_coconut_typevar_A_9, AnyValue], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_9]]:  #304 (line in Coconut source)
    """
    arraySetOf :: Ord a => TomlBiMap a AnyValue -> Key -> TomlCodec (Set a)
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Set(b), name)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arraySetOf)  #304 (line in Coconut source)


arrayHashSetOf = arraySetOf  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def arrayIntSet(name: _Name) -> TomlCodec[frozenset[_builtins.int]]:  #314 (line in Coconut source)
    """
    arrayIntSet :: Key -> TomlCodec IntSet
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_IntSet, name)  #318 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayIntSet)  #314 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def table(codec: TomlCodec[_coconut_typevar_A_10], name: _Name) -> TomlCodec[_coconut_typevar_A_10]:  #324 (line in Coconut source)
    """
    table :: TomlCodec a -> Key -> TomlCodec a
    """  #327 (line in Coconut source)
    _coconut_where_k_1 = key_(name)  #334 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #328 (line in Coconut source)
        lambda toml: maybe(  #329 (line in Coconut source)
            T.cast(T.Any, Failure([TableNotFound(_coconut_where_k_1),])), _coconut_partial(handleTableErrors, codec, _coconut_where_k_1), _outer(_coconut_where_k_1.unKey, toml)),  #330 (line in Coconut source)
        lambda x: _in_table(_coconut_where_k_1, _written(codec, x)))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #324 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def _in_table(k: Key, contents: TomlState[_coconut_typevar_A_11]) -> TomlState[_coconut_typevar_A_11]:  #337 (line in Coconut source)
    """Adds something to the table with this name, or to a new one."""  #338 (line in Coconut source)

    def added(toml: TOML) -> (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11], TOML]):  #340 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_new_0 = contents.unTomlState(  #342 (line in Coconut source)
            maybe(TOML(), ident, lookup(k, toml.tomlTables)))  #343 (line in Coconut source)

        return (_coconut_where_x_0, insertTable(k, _coconut_where_new_0, toml))  #341 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"TOML": lambda: TOML, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11})  #340 (line in Coconut source)


    return _coconut_tail_call_of(TomlState)(added)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_table)  #337 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def handleTableErrors(  #349 (line in Coconut source)
    codec: TomlCodec[_coconut_typevar_A_12],  #350 (line in Coconut source)
    name: Key,  #351 (line in Coconut source)
    toml: TOML  #352 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], _coconut_typevar_A_12]:  #353 (line in Coconut source)
    """
    handleTableErrors :: TomlCodec a -> Key -> TOML -> Validation [TomlDecodeError] a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(_read(codec, toml).__bimap__)(_coconut_partial(mapTableErrors, name), ident)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleTableErrors)  #349 (line in Coconut source)


def mapTableErrors(name: Key, errors: _coconut.typing.Iterable[TomlDecodeError]) -> T.List[TomlDecodeError]:  #360 (line in Coconut source)
    """
    mapTableErrors :: Key -> [TomlDecodeError] -> [TomlDecodeError]
    -- with the name of the table that they're in
    """  #364 (line in Coconut source)
    return [_in(name, e) for e in errors]  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTableErrors)  #360 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def _in(name: Key, e: TomlDecodeError) -> TomlDecodeError:  #368 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, KeyNotFound, 'KeyNotFound', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TableNotFound, 'TableNotFound', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TableArrayNotFound, 'TableArrayNotFound', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        if _coconut.isinstance(e, KeyNotFound):  #370 (line in Coconut source)
            _coconut_case_k_0 = _coconut.fields_of(KeyNotFound)(e)[0]  #370 (line in Coconut source)
            return KeyNotFound(name.__mappend__(_coconut_case_k_0))  #370 (line in Coconut source)
        if _coconut.isinstance(e, TableNotFound):  #371 (line in Coconut source)
            _coconut_case_k_1 = _coconut.fields_of(TableNotFound)(e)[0]  #371 (line in Coconut source)
            return TableNotFound(name.__mappend__(_coconut_case_k_1))  #371 (line in Coconut source)
        if _coconut.isinstance(e, TableArrayNotFound):  #372 (line in Coconut source)
            _coconut_case_k_2 = _coconut.fields_of(TableArrayNotFound)(e)[0]  #372 (line in Coconut source)
            return TableArrayNotFound(name.__mappend__(_coconut_case_k_2))  #372 (line in Coconut source)
        return e  #373 (line in Coconut source)


else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params('0 name, e', {"name": 'Key', "e": 'TomlDecodeError', "return": 'TomlDecodeError'})  #369 (line in Coconut source)
    def _in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if not _coconut_match_check_2:  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #370 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, KeyNotFound):  #370 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, KeyNotFound, 'KeyNotFound', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_10[0]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_2 = True  #370 (line in Coconut source)
            if _coconut_match_check_2:  #370 (line in Coconut source)
                name = _coconut_match_set_name_name  #370 (line in Coconut source)
                k = _coconut_match_set_name_k  #370 (line in Coconut source)

                return _coconut_tail_call_of(KeyNotFound)(name.__mappend__(k))  #370 (line in Coconut source)

        if not _coconut_match_check_2:  #371 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TableNotFound):  #371 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TableNotFound, 'TableNotFound', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #371 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_12[0]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_2 = True  #371 (line in Coconut source)
            if _coconut_match_check_2:  #371 (line in Coconut source)
                name = _coconut_match_set_name_name  #371 (line in Coconut source)
                k = _coconut_match_set_name_k  #371 (line in Coconut source)

                return _coconut_tail_call_of(TableNotFound)(name.__mappend__(k))  #371 (line in Coconut source)

        if not _coconut_match_check_2:  #372 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, TableArrayNotFound):  #372 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, TableArrayNotFound, 'TableArrayNotFound', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_2 = True  #372 (line in Coconut source)
            if _coconut_match_check_2:  #372 (line in Coconut source)
                name = _coconut_match_set_name_name  #372 (line in Coconut source)
                k = _coconut_match_set_name_k  #372 (line in Coconut source)

                return _coconut_tail_call_of(TableArrayNotFound)(name.__mappend__(k))  #372 (line in Coconut source)

        if not _coconut_match_check_2:  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #373 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_15  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                e = _coconut_match_set_name_e  #373 (line in Coconut source)

                return e  #373 (line in Coconut source)



        if _coconut_match_check_2 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in:', _coconut_match_args, _coconut_match_kwargs)  #368 (line in Coconut source)




@_coconut_tco  #376 (line in Coconut source)
def _add_tables(k: Key, tables: T.Tuple[TOML, ...], toml: TOML) -> TOML:  #376 (line in Coconut source)
    if tables:  #379 (line in Coconut source)
        return _coconut_tail_call_of(insertTableArrays)(k, (*toml.tomlTableArrays.get(k, ()), *tables), toml)  #378 (line in Coconut source)
    return toml  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_tables)  #376 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def nonEmpty(codec: TomlCodec[_coconut_typevar_A_13], name: _Name) -> TomlCodec[NonEmpty[_coconut_typevar_A_13]]:  #384 (line in Coconut source)
    """
    nonEmpty :: TomlCodec a -> Key -> TomlCodec (NonEmpty a)
    -- an array of tables
    """  #388 (line in Coconut source)
    _coconut_where_k_2 = key_(name)  #396 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #389 (line in Coconut source)
        lambda toml: (  #390 (line in Coconut source)
            _tables(codec, _coconut_where_k_2, toml).__fmap__(lambda xs: NonEmpty(xs[0], xs[1:])) if _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), _coconut_where_k_2, toml) != nothing  #391 (line in Coconut source)
            else Failure([TableArrayNotFound(_coconut_where_k_2),])),  #392 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (Just(xs), _add_tables(_coconut_where_k_2, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #384 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def _tables(  #399 (line in Coconut source)
    codec: TomlCodec[_coconut_typevar_A_14],  #400 (line in Coconut source)
    k: Key,  #401 (line in Coconut source)
    toml: TOML  #402 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], T.List[_coconut_typevar_A_14]]:  #403 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(  #404 (line in Coconut source)
        traverse(  #405 (line in Coconut source)
            _coconut_partial(handleTableErrors, codec, k),  #406 (line in Coconut source)
            [*maybe((), ident, _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), k, toml)),]),  #407 (line in Coconut source)
        Success([]))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables)  #399 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def list(codec: TomlCodec[_coconut_typevar_A_15], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_15]]:  #413 (line in Coconut source)
    """
    list :: TomlCodec a -> Key -> TomlCodec [a]
    -- an array of tables, which isn't there if the list is empty
    """  #417 (line in Coconut source)
    _coconut_where_k_3 = key_(name)  #422 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #418 (line in Coconut source)
        lambda toml: _tables(codec, _coconut_where_k_3, toml),  #419 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (Just(xs), _add_tables(_coconut_where_k_3, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #413 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def set(codec: TomlCodec[_coconut_typevar_A_16], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_16]]:  #425 (line in Coconut source)
    """
    set :: Ord a => TomlCodec a -> Key -> TomlCodec (Set a)
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda xs: sorted(T.cast(T.Any, xs)), frozenset, list(codec, name))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #425 (line in Coconut source)


hashSet = intSet = set  #432 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def map(  #435 (line in Coconut source)
    keyCodec: TomlCodec[_coconut_typevar_K_0],  #436 (line in Coconut source)
    valCodec: TomlCodec[_coconut_typevar_V_0],  #437 (line in Coconut source)
    name: _Name  #438 (line in Coconut source)
    ) -> TomlCodec[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #439 (line in Coconut source)
    """
    map :: Ord k => TomlCodec k -> TomlCodec v -> Key -> TomlCodec (Map k v)
    -- an array of tables, each with a key and a value in it
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda m: [*m.items(),], frozendict, list(pair(keyCodec, valCodec), name))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #435 (line in Coconut source)


hashMap = intMap = map  #447 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #450 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #450 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def tableMap(  #450 (line in Coconut source)
    keys: TomlBiMap[Key, _coconut_typevar_K_1],  #451 (line in Coconut source)
    valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_1]],  #452 (line in Coconut source)
    name: _Name  #453 (line in Coconut source)
    ) -> TomlCodec[T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #454 (line in Coconut source)
    """
    tableMap :: Ord k => TomlBiMap Key k -> (Key -> TomlCodec v) -> Key -> TomlCodec (Map k v)
    -- a table whose names are the keys: tableMap(_KeyText, text, "colors")
    """  #458 (line in Coconut source)
    _coconut_where_k_4 = key_(name)  #463 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #459 (line in Coconut source)
        lambda toml: maybe(T.cast(T.Any, Success(frozendict())), _coconut_partial(_table_map, keys, valCodec), _outer(_coconut_where_k_4.unKey, toml)),  #460 (line in Coconut source)
        lambda m: _in_table(_coconut_where_k_4, TomlState(lambda toml: reduce(_coconut_partial(_map_entry, keys, valCodec), m.items(), (Just(m), toml)))))  #461 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableMap)  #450 (line in Coconut source)


tableHashMap = tableIntMap = tableMap  #466 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #469 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def _table_map(  #469 (line in Coconut source)
    keys: TomlBiMap[Key, _coconut_typevar_K_2],  #470 (line in Coconut source)
    valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_2]],  #471 (line in Coconut source)
    toml: TOML  #472 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]]:  #473 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf(  #474 (line in Coconut source)
        traverse(  #475 (line in Coconut source)
            lambda k: whenLeftBiMapError(  #476 (line in Coconut source)
                k, keys.forward(k), lambda x: _read(valCodec(k), toml).__fmap__(lambda y: (x, y))), [  #477 (line in Coconut source)
                *toml.tomlPairs,  #480 (line in Coconut source)
                *(Key((piece,)) for piece in toml.tomlTables),  #481 (line in Coconut source)
                *toml.tomlTableArrays]),  #482 (line in Coconut source)
        Success([])  #485 (line in Coconut source)
        ).__fmap__)(frozendict)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_map)  #469 (line in Coconut source)


def _map_entry(  #489 (line in Coconut source)
    keys: TomlBiMap[Key, T.Any], valCodec: _coconut.typing.Callable[[Key], TomlCodec[T.Any]], done: (_coconut.typing.Tuple[T.Any, TOML]), entry: (_coconut.typing.Tuple[T.Any, T.Any])) -> (  #490 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, TOML]):  #491 (line in Coconut source)
    _coconut_case_match_to_0 = keys.backward(entry[0])  #492 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #493 (line in Coconut source)
    if TYPE_CHECKING:  #493 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #493 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_sentinel  #493 (line in Coconut source)
        k = _coconut_sentinel  #493 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #493 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #493 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_16[0]  #493 (line in Coconut source)
            _coconut_case_match_check_0 = True  #493 (line in Coconut source)
    if _coconut_case_match_check_0:  #493 (line in Coconut source)
        k = _coconut_match_set_name_k  #493 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #493 (line in Coconut source)
        return (done[0], _written(valCodec(k), entry[1]).unTomlState(done[1])[1])  #493 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #494 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #494 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #494 (line in Coconut source)
                _coconut_case_match_check_0 = True  #494 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #494 (line in Coconut source)
            return (nothing, done[1])  #494 (line in Coconut source)


# Tuples:


    if _coconut_case_match_check_0 is False:  #492 (line in Coconut source)
        if TYPE_CHECKING:  #492 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #492 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #492 (line in Coconut source)
                _coconut.match_already_handled()  #492 (line in Coconut source)
            else:  #492 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #492 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #492 (line in Coconut source)

    raise _coconut_MatchError('match keys.backward(entry[0]):', _coconut_case_match_to_0)  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_entry)  #489 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #500 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #500 (line in Coconut source)
def pair(codec1: TomlCodec[_coconut_typevar_A_17], codec2: TomlCodec[_coconut_typevar_B_1]) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_B_1])]:  #500 (line in Coconut source)
    """
    pair :: TomlCodec a -> TomlCodec b -> TomlCodec (a, b)
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #500 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def triple(codec1: TomlCodec[_coconut_typevar_A_18], codec2: TomlCodec[_coconut_typevar_B_2], codec3: TomlCodec[_coconut_typevar_C_0]) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_18, _coconut_typevar_B_2, _coconut_typevar_C_0])]:  #507 (line in Coconut source)
    """
    triple :: TomlCodec a -> TomlCodec b -> TomlCodec c -> TomlCodec (a, b, c)
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2, codec3))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triple)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _each(codecs: _coconut.typing.Sequence[T.Any]) -> TomlCodec[T.Any]:  #514 (line in Coconut source)
    """A tuple, each of whose elements has its own codec."""  #515 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #516 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda c: _read(c, toml), [*codecs,]), Success([])).__fmap__(  #517 (line in Coconut source)
            tuple),  #518 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (  #520 (line in Coconut source)
            Just(xs),  #521 (line in Coconut source)
            reduce(  #522 (line in Coconut source)
                lambda t, item: _written(item[0], item[1]).unTomlState(t)[1],  #523 (line in Coconut source)
                zip(codecs, xs),  #524 (line in Coconut source)
                toml))))  #525 (line in Coconut source)


# Monoids, which are mempty if they aren't there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #514 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _monoid(tp: T.Any, codec: TomlCodec[T.Any]) -> TomlCodec[T.Any]:  #534 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: Just(x.unwrap()), _coconut_partial(maybe, tp.__mempty__(), tp), dioptional(codec))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monoid)  #534 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def all(name: _Name) -> TomlCodec[All]:  #538 (line in Coconut source)
    """
    all :: Key -> TomlCodec All
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(All, bool(name))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #538 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def any(name: _Name) -> TomlCodec[Any]:  #545 (line in Coconut source)
    """
    any :: Key -> TomlCodec Any
    """  #548 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Any, bool(name))  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #545 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def sum(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Sum]:  #552 (line in Coconut source)
    """
    sum :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Sum a)
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Sum, codec(name))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def product(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Product]:  #559 (line in Coconut source)
    """
    product :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Product a)
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Product, codec(name))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #559 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def first(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[First]:  #566 (line in Coconut source)
    """
    first :: (Key -> TomlCodec a) -> Key -> TomlCodec (First a)
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(First, dioptional(codec(name)))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def last(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Last]:  #573 (line in Coconut source)
    """
    last :: (Key -> TomlCodec a) -> Key -> TomlCodec (Last a)
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(Last, dioptional(codec(name)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #573 (line in Coconut source)


__all__ = [  #580 (line in Coconut source)
    "match_",  #581 (line in Coconut source)
    "whenLeftBiMapError",  #582 (line in Coconut source)
    "bool",  #583 (line in Coconut source)
    "integer",  #584 (line in Coconut source)
    "int",  #585 (line in Coconut source)
    "natural",  #586 (line in Coconut source)
    "word",  #587 (line in Coconut source)
    "word8",  #588 (line in Coconut source)
    "double",  #589 (line in Coconut source)
    "text",  #590 (line in Coconut source)
    "float",  #591 (line in Coconut source)
    "string",  #592 (line in Coconut source)
    "byteString",  #593 (line in Coconut source)
    "byteStringArray",  #594 (line in Coconut source)
    "zonedTime",  #595 (line in Coconut source)
    "localTime",  #596 (line in Coconut source)
    "day",  #597 (line in Coconut source)
    "timeOfDay",  #598 (line in Coconut source)
    "textBy",  #599 (line in Coconut source)
    "read",  #600 (line in Coconut source)
    "enumBounded",  #601 (line in Coconut source)
    "hardcoded",  #602 (line in Coconut source)
    "validate",  #603 (line in Coconut source)
    "validateIf",  #604 (line in Coconut source)
    "arrayOf",  #605 (line in Coconut source)
    "arrayNonEmptyOf",  #606 (line in Coconut source)
    "arraySetOf",  #607 (line in Coconut source)
    "arrayHashSetOf",  #608 (line in Coconut source)
    "arrayIntSet",  #609 (line in Coconut source)
    "table",  #610 (line in Coconut source)
    "handleTableErrors",  #611 (line in Coconut source)
    "mapTableErrors",  #612 (line in Coconut source)
    "nonEmpty",  #613 (line in Coconut source)
    "list",  #614 (line in Coconut source)
    "set",  #615 (line in Coconut source)
    "hashSet",  #616 (line in Coconut source)
    "map",  #617 (line in Coconut source)
    "hashMap",  #618 (line in Coconut source)
    "tableMap",  #619 (line in Coconut source)
    "tableHashMap",  #620 (line in Coconut source)
    "pair",  #621 (line in Coconut source)
    "triple",  #622 (line in Coconut source)
    "all",  #623 (line in Coconut source)
    "any",  #624 (line in Coconut source)
    "sum",  #625 (line in Coconut source)
    "product",  #626 (line in Coconut source)
    "first",  #627 (line in Coconut source)
    "last"]  #628 (line in Coconut source)
