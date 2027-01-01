#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cf45344

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import builtins as _builtins  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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

@_coconut_tco  #74 (line in Coconut source)
def match_(b: TomlBiMap[_coconut_typevar_A_0, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_0]:  #71 (line in Coconut source)
    """
    match :: TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #74 (line in Coconut source)
    _coconut_where_k_0 = key_(name)  #83 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #75 (line in Coconut source)
        lambda toml: maybe(  #76 (line in Coconut source)
            Failure([KeyNotFound(_coconut_where_k_0),]),  #77 (line in Coconut source)
            lambda v: whenLeftBiMapError(_coconut_where_k_0, b.backward(v), Success),  #78 (line in Coconut source)
            _at(((lambda _coconut_obj: _coconut_obj.tomlPairs) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlPairs")), _coconut_where_k_0, toml)),  #79 (line in Coconut source)
        lambda x: _writing(x, _coconut_where_k_0, b.forward(x)))  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #71 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _at(where_: _coconut.typing.Callable[[TOML], T.Mapping[Key, T.Any]], k: Key, toml: TOML) -> Maybe[T.Any]:  #86 (line in Coconut source)
    """
    What's at a name, in the table that it's in, going by the document as nested
    gives it, so that [a] and b = 1 are the same as a.b = 1.
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outer(k.unKey[:-1], toml), (lambda table: (  #91 (line in Coconut source)
        Just(xs[last])  #92 (line in Coconut source)
        if (last := Key(k.unKey[-1:])) in (xs := where_(table))  #93 (line in Coconut source)
        else nothing)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #86 (line in Coconut source)


def _outer(pieces: T.Tuple[str, ...], toml: TOML) -> Maybe[TOML]:  #98 (line in Coconut source)
    return reduce(  #99 (line in Coconut source)
        lambda table, piece: (bind)(table, (lambda t: lookup(Key((piece,)), t.tomlTables))),  #100 (line in Coconut source)
        pieces,  #101 (line in Coconut source)
        Just(toml))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outer)  #98 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _writing(x: _coconut_typevar_A_1, k: Key, v: Either[TomlBiMapError, AnyValue]) -> TomlState[_coconut_typevar_A_1]:  #106 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #106 (line in Coconut source)
            if _coconut.isinstance(v, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(v, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(v)  #106 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut.isinstance(v, Right):  #108 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(v))[0]  #108 (line in Coconut source)
            return TomlState(lambda toml: (Just(x), insertKeyVal(k, _coconut_case_v_0, toml)))  #108 (line in Coconut source)
        if _coconut.isinstance(v, Left):  #109 (line in Coconut source)
            return TomlState.__empty__()  #109 (line in Coconut source)


        raise _coconut.NotImplementedError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('3 x, k, v', {"k": 'Key', "v": 'Either[TomlBiMapError, AnyValue]'})  #106 (line in Coconut source)
    def _writing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #108 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                k = _coconut_match_set_name_k  #108 (line in Coconut source)
                v = _coconut_match_set_name_v  #108 (line in Coconut source)

                return _coconut_tail_call_of(TomlState)(lambda toml: (Just(x), insertKeyVal(k, v, toml)))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 3:  #109 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #109 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return _coconut_tail_call_of(TomlState.__empty__)()  #109 (line in Coconut source)



        if not _coconut_match_check_0:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writing[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #106 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #112 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def whenLeftBiMapError(name: Key, e: Either[TomlBiMapError, _coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]]) -> Validation[T.List[TomlDecodeError], _coconut_typevar_B_0]:  #112 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(e)  #112 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #121 (line in Coconut source)
            _coconut_case_e_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #121 (line in Coconut source)
            return Failure([BiMapError(name, _coconut_case_e_0),])  #121 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #122 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #122 (line in Coconut source)
            return func(x)  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('2 name, e, func', {"name": 'Key'})  #112 (line in Coconut source)
    def whenLeftBiMapError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """
    whenLeftBiMapError :: Key -> Either TomlBiMapError a -> (a -> Validation [TomlDecodeError] b) -> Validation [TomlDecodeError] b
    """  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #121 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_5[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                name = _coconut_match_set_name_name  #121 (line in Coconut source)
                e = _coconut_match_set_name_e  #121 (line in Coconut source)

                return _coconut_tail_call_of(Failure)([BiMapError(name, e),])  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #122 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #122 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                func = _coconut_match_set_name_func  #122 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #122 (line in Coconut source)



        if not _coconut_match_check_1:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenLeftBiMapError[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #112 (line in Coconut source)




@_coconut_tco  #125 (line in Coconut source)
def bool(name: _Name) -> TomlCodec[_builtins.bool]:  #125 (line in Coconut source)
    """
    bool :: Key -> TomlCodec Bool
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Bool, name)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def integer(name: _Name) -> TomlCodec[_builtins.int]:  #132 (line in Coconut source)
    """
    integer :: Key -> TomlCodec Integer
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Integer, name)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def int(name: _Name) -> TomlCodec[_builtins.int]:  #139 (line in Coconut source)
    """
    int :: Key -> TomlCodec Int
    -- which has to fit in 64 bits
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Int, name)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def natural(name: _Name) -> TomlCodec[Natural]:  #147 (line in Coconut source)
    """
    natural :: Key -> TomlCodec Natural
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Natural, name)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natural)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def word(name: _Name) -> TomlCodec[Word64]:  #154 (line in Coconut source)
    """
    word :: Key -> TomlCodec Word
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word, name)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def word8(name: _Name) -> TomlCodec[Word8]:  #161 (line in Coconut source)
    """
    word8 :: Key -> TomlCodec Word8
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Word8, name)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word8)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def double(name: _Name) -> TomlCodec[_builtins.float]:  #168 (line in Coconut source)
    """
    double :: Key -> TomlCodec Double
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Double, name)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def text(name: _Name) -> TomlCodec[_builtins.str]:  #175 (line in Coconut source)
    """
    text :: Key -> TomlCodec Text
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Text, name)  #179 (line in Coconut source)


# (these are the same types in Python)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #175 (line in Coconut source)


float = double  #183 (line in Coconut source)
string = lazyText = text  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def byteString(name: _Name) -> TomlCodec[_builtins.bytes]:  #187 (line in Coconut source)
    """
    byteString :: Key -> TomlCodec ByteString
    -- as text
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteString, name)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def byteStringArray(name: _Name) -> TomlCodec[_builtins.bytes]:  #195 (line in Coconut source)
    """
    byteStringArray :: Key -> TomlCodec ByteString
    -- as an array of numbers
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ByteStringArray, name)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringArray)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def zonedTime(name: _Name) -> TomlCodec[ZonedTime]:  #203 (line in Coconut source)
    """
    zonedTime :: Key -> TomlCodec ZonedTime
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_ZonedTime, name)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTime)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def localTime(name: _Name) -> TomlCodec[LocalTime]:  #210 (line in Coconut source)
    """
    localTime :: Key -> TomlCodec LocalTime
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_LocalTime, name)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTime)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def day(name: _Name) -> TomlCodec[Day]:  #217 (line in Coconut source)
    """
    day :: Key -> TomlCodec Day
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Day, name)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(day)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def timeOfDay(name: _Name) -> TomlCodec[TimeOfDay]:  #224 (line in Coconut source)
    """
    timeOfDay :: Key -> TomlCodec TimeOfDay
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TimeOfDay, name)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDay)  #224 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def textBy(  #231 (line in Coconut source)
    to: _coconut.typing.Callable[[_coconut_typevar_A_3], _builtins.str],  #232 (line in Coconut source)
    parse: _coconut.typing.Callable[[_builtins.str], Either[_builtins.str, _coconut_typevar_A_3]],  #233 (line in Coconut source)
    name: _Name  #234 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_3]:  #235 (line in Coconut source)
    """
    textBy :: (a -> Text) -> (Text -> Either Text a) -> Key -> TomlCodec a
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_TextBy(to, parse), name)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBy)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def read(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #242 (line in Coconut source)
    """
    read :: (Show a, Read a) => Key -> TomlCodec a
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Read(tp), name)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def enumBounded(tp: T.Any, name: _Name) -> TomlCodec[T.Any]:  #249 (line in Coconut source)
    """
    enumBounded :: (Bounded a, Enum a, Show a) => Key -> TomlCodec a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_EnumBounded(tp), name)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumBounded)  #249 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def hardcoded(x: _coconut_typevar_A_4, b: TomlBiMap[_coconut_typevar_A_4, AnyValue], name: _Name) -> TomlCodec[_coconut_typevar_A_4]:  #256 (line in Coconut source)
    """
    hardcoded :: (Show a, Eq a) => a -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Hardcoded(x).__andThen__(b), name)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hardcoded)  #256 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def validate(  #263 (line in Coconut source)
    check: _coconut.typing.Callable[[_coconut_typevar_A_5], Either[_builtins.str, _coconut_typevar_A_5]],  #264 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_5, AnyValue],  #265 (line in Coconut source)
    name: _Name  #266 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_5]:  #267 (line in Coconut source)
    """
    validate :: (a -> Either Text a) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Validate(check, b), name)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #263 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def validateIf(  #274 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_6], _builtins.bool],  #275 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_6, AnyValue],  #276 (line in Coconut source)
    name: _Name  #277 (line in Coconut source)
    ) -> TomlCodec[_coconut_typevar_A_6]:  #278 (line in Coconut source)
    """
    validateIf :: (a -> Bool) -> TomlBiMap a AnyValue -> Key -> TomlCodec a
    """  #281 (line in Coconut source)
    _coconut_where_message_0 = f"Value does not pass the validation for key: {prettyKey(key_(name))}"  #283 (line in Coconut source)


    # Arrays:


    return _coconut_tail_call_of(validate)(lambda x: Right(x) if pred(x) else Left(_coconut_where_message_0), b, name)  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateIf)  #274 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def arrayOf(b: TomlBiMap[_coconut_typevar_A_7, AnyValue], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_7]]:  #289 (line in Coconut source)
    """
    arrayOf :: TomlBiMap a AnyValue -> Key -> TomlCodec [a]
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Array(b), name)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayOf)  #289 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def arrayNonEmptyOf(  #296 (line in Coconut source)
    b: TomlBiMap[_coconut_typevar_A_8, AnyValue],  #297 (line in Coconut source)
    name: _Name  #298 (line in Coconut source)
    ) -> TomlCodec[NonEmpty[_coconut_typevar_A_8]]:  #299 (line in Coconut source)
    """
    arrayNonEmptyOf :: TomlBiMap a AnyValue -> Key -> TomlCodec (NonEmpty a)
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_NonEmpty(b), name)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayNonEmptyOf)  #296 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def arraySetOf(b: TomlBiMap[_coconut_typevar_A_9, AnyValue], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_9]]:  #306 (line in Coconut source)
    """
    arraySetOf :: Ord a => TomlBiMap a AnyValue -> Key -> TomlCodec (Set a)
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_Set(b), name)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arraySetOf)  #306 (line in Coconut source)


arrayHashSetOf = arraySetOf  #313 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def arrayIntSet(name: _Name) -> TomlCodec[frozenset[_builtins.int]]:  #316 (line in Coconut source)
    """
    arrayIntSet :: Key -> TomlCodec IntSet
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(match_)(_IntSet, name)  #320 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayIntSet)  #316 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def table(codec: TomlCodec[_coconut_typevar_A_10], name: _Name) -> TomlCodec[_coconut_typevar_A_10]:  #326 (line in Coconut source)
    """
    table :: TomlCodec a -> Key -> TomlCodec a
    """  #329 (line in Coconut source)
    _coconut_where_k_1 = key_(name)  #338 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #330 (line in Coconut source)
        lambda toml: maybe(  #331 (line in Coconut source)
            T.cast(T.Any, Failure([TableNotFound(_coconut_where_k_1),])),  #332 (line in Coconut source)
            _coconut_partial(handleTableErrors, codec, _coconut_where_k_1),  #333 (line in Coconut source)
            _outer(_coconut_where_k_1.unKey, toml)),  #334 (line in Coconut source)
        lambda x: _in_table(_coconut_where_k_1, _written(codec, x)))  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #326 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def _in_table(k: Key, contents: TomlState[_coconut_typevar_A_11]) -> TomlState[_coconut_typevar_A_11]:  #341 (line in Coconut source)
    """Adds something to the table with this name, or to a new one."""  #342 (line in Coconut source)

    def added(toml: TOML) -> (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11], TOML]):  #344 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_new_0 = contents.unTomlState(  #346 (line in Coconut source)
            maybe(TOML(), ident, lookup(k, toml.tomlTables)))  #347 (line in Coconut source)

        return (_coconut_where_x_0, insertTable(k, _coconut_where_new_0, toml))  #345 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"TOML": lambda: TOML, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11})  #344 (line in Coconut source)


    return _coconut_tail_call_of(TomlState)(added)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_table)  #341 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def handleTableErrors(  #353 (line in Coconut source)
    codec: TomlCodec[_coconut_typevar_A_12],  #354 (line in Coconut source)
    name: Key,  #355 (line in Coconut source)
    toml: TOML  #356 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], _coconut_typevar_A_12]:  #357 (line in Coconut source)
    """
    handleTableErrors :: TomlCodec a -> Key -> TOML -> Validation [TomlDecodeError] a
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_read(codec, toml).__bimap__)(_coconut_partial(mapTableErrors, name), ident)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleTableErrors)  #353 (line in Coconut source)


def mapTableErrors(name: Key, errors: _coconut.typing.Iterable[TomlDecodeError]) -> T.List[TomlDecodeError]:  #364 (line in Coconut source)
    """
    mapTableErrors :: Key -> [TomlDecodeError] -> [TomlDecodeError]
    -- with the name of the table that they're in
    """  #368 (line in Coconut source)
    return [_in(name, e) for e in errors]  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTableErrors)  #364 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _in(name: Key, e: TomlDecodeError) -> TomlDecodeError:  #372 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, KeyNotFound, 'KeyNotFound', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TableNotFound, 'TableNotFound', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TableArrayNotFound, 'TableArrayNotFound', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
        if _coconut.isinstance(e, KeyNotFound):  #374 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(KeyNotFound)(e))[0]  #374 (line in Coconut source)
            return KeyNotFound(name.__mappend__(_coconut_case_k_0))  #374 (line in Coconut source)
        if _coconut.isinstance(e, TableNotFound):  #375 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(TableNotFound)(e))[0]  #375 (line in Coconut source)
            return TableNotFound(name.__mappend__(_coconut_case_k_1))  #375 (line in Coconut source)
        if _coconut.isinstance(e, TableArrayNotFound):  #376 (line in Coconut source)
            _coconut_case_k_2 = _coconut.data_fields_tuple(_coconut.fields_of(TableArrayNotFound)(e))[0]  #376 (line in Coconut source)
            return TableArrayNotFound(name.__mappend__(_coconut_case_k_2))  #376 (line in Coconut source)
        return e  #377 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('0 name, e', {"name": 'Key', "e": 'TomlDecodeError', "return": 'TomlDecodeError'})  #372 (line in Coconut source)
    def _in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_2:  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, KeyNotFound if TYPE_CHECKING or _coconut_type(KeyNotFound) is _coconut_type else _coconut_checkable(KeyNotFound)):  #374 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, KeyNotFound, 'KeyNotFound', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_10[0]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_2 = True  #374 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #374 (line in Coconut source)
                        _coconut_match_check_2 = None  #374 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, KeyNotFound, 'KeyNotFound', 1, ())  #374 (line in Coconut source)
            if _coconut_match_check_2:  #374 (line in Coconut source)
                name = _coconut_match_set_name_name  #374 (line in Coconut source)
                k = _coconut_match_set_name_k  #374 (line in Coconut source)

                return _coconut_tail_call_of(KeyNotFound)(name.__mappend__(k))  #374 (line in Coconut source)

        if not _coconut_match_check_2:  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TableNotFound if TYPE_CHECKING or _coconut_type(TableNotFound) is _coconut_type else _coconut_checkable(TableNotFound)):  #375 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TableNotFound, 'TableNotFound', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_12[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_2 = True  #375 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #375 (line in Coconut source)
                        _coconut_match_check_2 = None  #375 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, TableNotFound, 'TableNotFound', 1, ())  #375 (line in Coconut source)
            if _coconut_match_check_2:  #375 (line in Coconut source)
                name = _coconut_match_set_name_name  #375 (line in Coconut source)
                k = _coconut_match_set_name_k  #375 (line in Coconut source)

                return _coconut_tail_call_of(TableNotFound)(name.__mappend__(k))  #375 (line in Coconut source)

        if not _coconut_match_check_2:  #376 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #376 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, TableArrayNotFound if TYPE_CHECKING or _coconut_type(TableArrayNotFound) is _coconut_type else _coconut_checkable(TableArrayNotFound)):  #376 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, TableArrayNotFound, 'TableArrayNotFound', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_2 = True  #376 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #376 (line in Coconut source)
                        _coconut_match_check_2 = None  #376 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, TableArrayNotFound, 'TableArrayNotFound', 1, ())  #376 (line in Coconut source)
            if _coconut_match_check_2:  #376 (line in Coconut source)
                name = _coconut_match_set_name_name  #376 (line in Coconut source)
                k = _coconut_match_set_name_k  #376 (line in Coconut source)

                return _coconut_tail_call_of(TableArrayNotFound)(name.__mappend__(k))  #376 (line in Coconut source)

        if not _coconut_match_check_2:  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #377 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_15  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_2 = True  #377 (line in Coconut source)
            if _coconut_match_check_2:  #377 (line in Coconut source)
                e = _coconut_match_set_name_e  #377 (line in Coconut source)

                return e  #377 (line in Coconut source)



        if not _coconut_match_check_2:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #372 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def _add_tables(k: Key, tables: T.Tuple[TOML, ...], toml: TOML) -> TOML:  #380 (line in Coconut source)
    if tables:  #382 (line in Coconut source)
        return _coconut_tail_call_of(insertTableArrays)(k, (*toml.tomlTableArrays.get(k, ()), *tables), toml)  #381 (line in Coconut source)
    return toml  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_tables)  #380 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def nonEmpty(codec: TomlCodec[_coconut_typevar_A_13], name: _Name) -> TomlCodec[NonEmpty[_coconut_typevar_A_13]]:  #387 (line in Coconut source)
    """
    nonEmpty :: TomlCodec a -> Key -> TomlCodec (NonEmpty a)
    -- an array of tables
    """  #391 (line in Coconut source)
    _coconut_where_k_2 = key_(name)  #405 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #392 (line in Coconut source)
        lambda toml: (  #393 (line in Coconut source)
            _tables(codec, _coconut_where_k_2, toml).__fmap__(lambda xs: NonEmpty(xs[0], xs[1:]))  #394 (line in Coconut source)
            if _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), _coconut_where_k_2, toml) != nothing  #395 (line in Coconut source)
            else Failure([TableArrayNotFound(_coconut_where_k_2),])),  #396 (line in Coconut source)
        lambda xs: TomlState(  #398 (line in Coconut source)
            lambda toml: (  #399 (line in Coconut source)
                Just(xs),  #400 (line in Coconut source)
                _add_tables(_coconut_where_k_2, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #387 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def _tables(  #408 (line in Coconut source)
    codec: TomlCodec[_coconut_typevar_A_14],  #409 (line in Coconut source)
    k: Key,  #410 (line in Coconut source)
    toml: TOML  #411 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], T.List[_coconut_typevar_A_14]]:  #412 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(  #413 (line in Coconut source)
        traverse(  #414 (line in Coconut source)
            _coconut_partial(handleTableErrors, codec, k),  #415 (line in Coconut source)
            [*maybe((), ident, _at(((lambda _coconut_obj: _coconut_obj.tomlTableArrays) if TYPE_CHECKING else _coconut.operator.attrgetter("tomlTableArrays")), k, toml)),]),  #416 (line in Coconut source)
        Success([]))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables)  #408 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def list(codec: TomlCodec[_coconut_typevar_A_15], name: _Name) -> TomlCodec[T.List[_coconut_typevar_A_15]]:  #422 (line in Coconut source)
    """
    list :: TomlCodec a -> Key -> TomlCodec [a]
    -- an array of tables, which isn't there if the list is empty
    """  #426 (line in Coconut source)
    _coconut_where_k_3 = key_(name)  #436 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #427 (line in Coconut source)
        lambda toml: _tables(codec, _coconut_where_k_3, toml),  #428 (line in Coconut source)
        lambda xs: TomlState(  #429 (line in Coconut source)
            lambda toml: (  #430 (line in Coconut source)
                Just(xs),  #431 (line in Coconut source)
                _add_tables(_coconut_where_k_3, tuple((execTomlCodec(codec, x) for x in toList(xs))), toml))))  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #422 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def set(codec: TomlCodec[_coconut_typevar_A_16], name: _Name) -> TomlCodec[frozenset[_coconut_typevar_A_16]]:  #439 (line in Coconut source)
    """
    set :: Ord a => TomlCodec a -> Key -> TomlCodec (Set a)
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda xs: sorted(T.cast(T.Any, xs)), frozenset, list(codec, name))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #439 (line in Coconut source)


hashSet = intSet = set  #446 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def map(  #449 (line in Coconut source)
    keyCodec: TomlCodec[_coconut_typevar_K_0],  #450 (line in Coconut source)
    valCodec: TomlCodec[_coconut_typevar_V_0],  #451 (line in Coconut source)
    name: _Name  #452 (line in Coconut source)
    ) -> TomlCodec[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]]:  #453 (line in Coconut source)
    """
    map :: Ord k => TomlCodec k -> TomlCodec v -> Key -> TomlCodec (Map k v)
    -- an array of tables, each with a key and a value in it
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda m: [*m.items(),], frozendict, list(pair(keyCodec, valCodec), name))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #449 (line in Coconut source)


hashMap = intMap = map  #461 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def tableMap(  #464 (line in Coconut source)
    keys: TomlBiMap[Key, _coconut_typevar_K_1],  #465 (line in Coconut source)
    valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_1]],  #466 (line in Coconut source)
    name: _Name  #467 (line in Coconut source)
    ) -> TomlCodec[T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #468 (line in Coconut source)
    """
    tableMap :: Ord k => TomlBiMap Key k -> (Key -> TomlCodec v) -> Key -> TomlCodec (Map k v)
    -- a table whose names are the keys: tableMap(_KeyText, text, "colors")
    """  #472 (line in Coconut source)
    _coconut_where_k_4 = key_(name)  #486 (line in Coconut source)


    return _coconut_tail_call_of(Codec)(  #473 (line in Coconut source)
        lambda toml: maybe(  #474 (line in Coconut source)
            T.cast(T.Any, Success(frozendict())),  #475 (line in Coconut source)
            _coconut_partial(_table_map, keys, valCodec),  #476 (line in Coconut source)
            _outer(_coconut_where_k_4.unKey, toml)),  #477 (line in Coconut source)
        lambda m: _in_table(  #479 (line in Coconut source)
            _coconut_where_k_4,  #480 (line in Coconut source)
            TomlState(  #481 (line in Coconut source)
                lambda toml: reduce(_coconut_partial(_map_entry, keys, valCodec), m.items(), (Just(m), toml)))))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableMap)  #464 (line in Coconut source)


tableHashMap = tableIntMap = tableMap  #489 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def _table_map(  #492 (line in Coconut source)
    keys: TomlBiMap[Key, _coconut_typevar_K_2],  #493 (line in Coconut source)
    valCodec: _coconut.typing.Callable[[Key], TomlCodec[_coconut_typevar_V_2]],  #494 (line in Coconut source)
    toml: TOML  #495 (line in Coconut source)
    ) -> Validation[T.List[TomlDecodeError], T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]]:  #496 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf(  #497 (line in Coconut source)
        traverse(  #498 (line in Coconut source)
            lambda k: whenLeftBiMapError(  #499 (line in Coconut source)
                k, keys.forward(k), lambda x: _read(valCodec(k), toml).__fmap__(lambda y: (x, y))), [  #500 (line in Coconut source)
                *toml.tomlPairs,  #503 (line in Coconut source)
                *(Key((piece,)) for piece in toml.tomlTables),  #504 (line in Coconut source)
                *toml.tomlTableArrays]),  #505 (line in Coconut source)
        Success([])  #508 (line in Coconut source)
        ).__fmap__)(frozendict)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_map)  #492 (line in Coconut source)


def _map_entry(  #512 (line in Coconut source)
    keys: TomlBiMap[Key, T.Any],  #513 (line in Coconut source)
    valCodec: _coconut.typing.Callable[[Key], TomlCodec[T.Any]],  #514 (line in Coconut source)
    done: (_coconut.typing.Tuple[T.Any, TOML]),  #515 (line in Coconut source)
    entry: (_coconut.typing.Tuple[T.Any, T.Any])) -> (  #516 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, TOML]):  #517 (line in Coconut source)
    _coconut_case_match_to_0 = keys.backward(entry[0])  #518 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #519 (line in Coconut source)
    if TYPE_CHECKING:  #519 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #519 (line in Coconut source)
        _coconut_match_set_name_k = _coconut.unmatched  #519 (line in Coconut source)
        k = _coconut.unmatched  #519 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #519 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #519 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_16[0]  #519 (line in Coconut source)
            _coconut_case_match_check_0 = True  #519 (line in Coconut source)
    if _coconut_case_match_check_0:  #519 (line in Coconut source)
        k = _coconut_match_set_name_k  #519 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #519 (line in Coconut source)
        return (done[0], _written(valCodec(k), entry[1]).unTomlState(done[1])[1])  #520 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #522 (line in Coconut source)
        if TYPE_CHECKING:  #522 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #522 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #522 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #522 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #522 (line in Coconut source)
                _coconut_case_match_check_0 = True  #522 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #522 (line in Coconut source)
            return (nothing, done[1])  #522 (line in Coconut source)


    # Tuples:


    if _coconut_case_match_check_0 is False:  #518 (line in Coconut source)
        if TYPE_CHECKING:  #518 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #518 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #518 (line in Coconut source)
                _coconut.match_already_handled()  #518 (line in Coconut source)
            else:  #518 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #518 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #518 (line in Coconut source)

    raise _coconut_MatchError('match keys.backward(entry[0]):', _coconut_case_match_to_0)  #518 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_entry)  #512 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #528 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #528 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def pair(codec1: TomlCodec[_coconut_typevar_A_17], codec2: TomlCodec[_coconut_typevar_B_1]) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_B_1])]:  #528 (line in Coconut source)
    """
    pair :: TomlCodec a -> TomlCodec b -> TomlCodec (a, b)
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #528 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #535 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #535 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #535 (line in Coconut source)

@_coconut_tco  #542 (line in Coconut source)
def triple(  #535 (line in Coconut source)
    codec1: TomlCodec[_coconut_typevar_A_18],  #536 (line in Coconut source)
    codec2: TomlCodec[_coconut_typevar_B_2],  #537 (line in Coconut source)
    codec3: TomlCodec[_coconut_typevar_C_0]  #538 (line in Coconut source)
    ) -> TomlCodec[(_coconut.typing.Tuple[_coconut_typevar_A_18, _coconut_typevar_B_2, _coconut_typevar_C_0])]:  #539 (line in Coconut source)
    """
    triple :: TomlCodec a -> TomlCodec b -> TomlCodec c -> TomlCodec (a, b, c)
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(_each)((codec1, codec2, codec3))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triple)  #535 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def _each(codecs: _coconut.typing.Sequence[T.Any]) -> TomlCodec[T.Any]:  #546 (line in Coconut source)
    """A tuple, each of whose elements has its own codec."""  #547 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #548 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda c: _read(c, toml), [*codecs,]), Success([])).__fmap__(  #549 (line in Coconut source)
            tuple),  #550 (line in Coconut source)
        lambda xs: TomlState(lambda toml: (  #552 (line in Coconut source)
            Just(xs),  #553 (line in Coconut source)
            reduce(  #554 (line in Coconut source)
                lambda t, item: _written(item[0], item[1]).unTomlState(t)[1],  #555 (line in Coconut source)
                zip(codecs, xs),  #556 (line in Coconut source)
                toml))))  #557 (line in Coconut source)


# Monoids, which are mempty if they aren't there:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #546 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _monoid(tp: T.Any, codec: TomlCodec[T.Any]) -> TomlCodec[T.Any]:  #566 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: Just(x.unwrap()), _coconut_partial(maybe, tp.__mempty__(), tp), dioptional(codec))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monoid)  #566 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def all(name: _Name) -> TomlCodec[All]:  #570 (line in Coconut source)
    """
    all :: Key -> TomlCodec All
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(All, bool(name))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #570 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def any(name: _Name) -> TomlCodec[Any]:  #577 (line in Coconut source)
    """
    any :: Key -> TomlCodec Any
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Any, bool(name))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def sum(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Sum]:  #584 (line in Coconut source)
    """
    sum :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Sum a)
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Sum, codec(name))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #584 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def product(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Product]:  #591 (line in Coconut source)
    """
    product :: Num a => (Key -> TomlCodec a) -> Key -> TomlCodec (Product a)
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(_monoid)(Product, codec(name))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #591 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def first(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[First]:  #598 (line in Coconut source)
    """
    first :: (Key -> TomlCodec a) -> Key -> TomlCodec (First a)
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(First, dioptional(codec(name)))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #598 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def last(codec: _coconut.typing.Callable[[_Name], TomlCodec[T.Any]], name: _Name) -> TomlCodec[Last]:  #605 (line in Coconut source)
    """
    last :: (Key -> TomlCodec a) -> Key -> TomlCodec (Last a)
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(diwrap)(Last, dioptional(codec(name)))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #605 (line in Coconut source)


__all__ = [  #612 (line in Coconut source)
    "match_",  #613 (line in Coconut source)
    "whenLeftBiMapError",  #614 (line in Coconut source)
    "bool",  #615 (line in Coconut source)
    "integer",  #616 (line in Coconut source)
    "int",  #617 (line in Coconut source)
    "natural",  #618 (line in Coconut source)
    "word",  #619 (line in Coconut source)
    "word8",  #620 (line in Coconut source)
    "double",  #621 (line in Coconut source)
    "text",  #622 (line in Coconut source)
    "float",  #623 (line in Coconut source)
    "string",  #624 (line in Coconut source)
    "byteString",  #625 (line in Coconut source)
    "byteStringArray",  #626 (line in Coconut source)
    "zonedTime",  #627 (line in Coconut source)
    "localTime",  #628 (line in Coconut source)
    "day",  #629 (line in Coconut source)
    "timeOfDay",  #630 (line in Coconut source)
    "textBy",  #631 (line in Coconut source)
    "read",  #632 (line in Coconut source)
    "enumBounded",  #633 (line in Coconut source)
    "hardcoded",  #634 (line in Coconut source)
    "validate",  #635 (line in Coconut source)
    "validateIf",  #636 (line in Coconut source)
    "arrayOf",  #637 (line in Coconut source)
    "arrayNonEmptyOf",  #638 (line in Coconut source)
    "arraySetOf",  #639 (line in Coconut source)
    "arrayHashSetOf",  #640 (line in Coconut source)
    "arrayIntSet",  #641 (line in Coconut source)
    "table",  #642 (line in Coconut source)
    "handleTableErrors",  #643 (line in Coconut source)
    "mapTableErrors",  #644 (line in Coconut source)
    "nonEmpty",  #645 (line in Coconut source)
    "list",  #646 (line in Coconut source)
    "set",  #647 (line in Coconut source)
    "hashSet",  #648 (line in Coconut source)
    "map",  #649 (line in Coconut source)
    "hashMap",  #650 (line in Coconut source)
    "tableMap",  #651 (line in Coconut source)
    "tableHashMap",  #652 (line in Coconut source)
    "pair",  #653 (line in Coconut source)
    "triple",  #654 (line in Coconut source)
    "all",  #655 (line in Coconut source)
    "any",  #656 (line in Coconut source)
    "sum",  #657 (line in Coconut source)
    "product",  #658 (line in Coconut source)
    "first",  #659 (line in Coconut source)
    "last"]  #660 (line in Coconut source)
