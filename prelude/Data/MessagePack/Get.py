#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41cd095c

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Data/MessagePack/Get.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MessagePack.Get (the msgpack package): reading each kind of value.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import liftA2  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getByteString  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getDoublebe  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getFloatbe  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getInt8  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getInt16be  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32be  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getInt64be  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16be  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getWord32be  #10 (line in Coconut source)
from prelude.Data.Binary.Get import getWord64be  #10 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _expected(what: str, tag: int) -> Get[T.Any]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)(f"expected {what}, but got the tag 0x{tag:02x}")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #26 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _after(what: str, choose: _coconut.typing.Callable[[int], _coconut.typing.Optional[Get[T.Any]]]) -> Get[T.Any]:  #30 (line in Coconut source)
    """What comes after a tag, or without one, if the tag says it all."""  #31 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag: (_expected(what, tag) if (__coconut_none_coalesce_0__ := choose(tag)) is None else __coconut_none_coalesce_0__))  #32 (line in Coconut source)


#: getNil :: Get ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #30 (line in Coconut source)


getNil: Get[Unit] = _after("nil", {0xc0: Get.__pure__(())}.get)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

#: getBool :: Get Bool
getBool: Get[bool] = _after(  #39 (line in Coconut source)
    "a bool", {0xc2: Get.__pure__(False), 0xc3: Get.__pure__(True)}.get)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)

_numbers: T.Dict[int, Get[int]] = {  #43 (line in Coconut source)
    0xcc: getWord8,  #44 (line in Coconut source)
    0xcd: getWord16be,  #45 (line in Coconut source)
    0xce: getWord32be,  #46 (line in Coconut source)
    0xcf: getWord64be,  #47 (line in Coconut source)
    0xd0: getInt8,  #48 (line in Coconut source)
    0xd1: getInt16be,  #49 (line in Coconut source)
    0xd2: getInt32be,  #50 (line in Coconut source)
    0xd3: getInt64be}  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _number(tag: int) -> _coconut.typing.Optional[Get[int]]:  #55 (line in Coconut source)
    if tag < 0x80:  #57 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(tag)  #57 (line in Coconut source)
    if tag >= 0xe0:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(tag - 0x100)  #58 (line in Coconut source)
    return _coconut_tail_call_of(_numbers.get)(tag)  #60 (line in Coconut source)


#: getInt :: Get Int
#: -- of any size
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #55 (line in Coconut source)


getInt: Get[int] = _after("an integer", _number)  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _within(low: int, high: int) -> Get[int]:  #69 (line in Coconut source)
    return _coconut_tail_call_of(getInt.__bind__)(  #70 (line in Coconut source)
        lambda n: Get.__pure__(n) if low <= n <= high else Get.__fail__(  #71 (line in Coconut source)
            f"{n} is out of range"))  #72 (line in Coconut source)


#: getInt64 :: Get Int64
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #69 (line in Coconut source)


getInt64: Get[int] = _within(-1 << 63, (1 << 63) - 1)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: getWord64 :: Get Word64
getWord64: Get[int] = _within(0, (1 << 64) - 1)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: getWord :: Get Word
getWord = getWord64  #84 (line in Coconut source)

#: getFloat :: Get Float
getFloat: Get[float] = _after("a float", {0xca: getFloatbe}.get)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

#: getDouble :: Get Double
getDouble: Get[float] = _after("a double", {0xcb: getDoublebe}.get)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _sized(short: int, room: int, tags: _coconut.typing.Sequence[_coconut.typing.Optional[int]], tag: int) -> _coconut.typing.Optional[Get[int]]:  #93 (line in Coconut source)
    """A length, in one of the forms of Put's _length."""  #94 (line in Coconut source)
    if short <= tag < short + room:  #97 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(tag - short)  #96 (line in Coconut source)
    return _coconut_tail_call_of(dict(zip(tags, (getWord8, getWord16be, getWord32be))).get)(tag)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #93 (line in Coconut source)


_str_size: Get[int] = _after("a string", _coconut_partial(_sized, 0xa0, 32, (0xd9, 0xda, 0xdb)))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

_bin_size: Get[int] = _after("bytes", _coconut_partial(_sized, 0, 0, (0xc4, 0xc5, 0xc6)))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)

_array_size: Get[int] = _after("an array", _coconut_partial(_sized, 0x90, 16, (None, 0xdc, 0xdd)))  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

_map_size: Get[int] = _after("a map", _coconut_partial(_sized, 0x80, 16, (None, 0xde, 0xdf)))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

_ext_size: Get[int] = _after(  #110 (line in Coconut source)
    "an extension",  #111 (line in Coconut source)
    lambda tag: (  #112 (line in Coconut source)
        Get.__pure__(1 << tag - 0xd4)  #113 (line in Coconut source)
        if 0xd4 <= tag <= 0xd8  #114 (line in Coconut source)
        else _sized(0, 0, (0xc7, 0xc8, 0xc9), tag)))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def _get_str() -> Get[str]:  #121 (line in Coconut source)
    bs = await _str_size.__bind__(getByteString)  #122 (line in Coconut source)
    text = safe_call(bs.decode, "utf-8")  #123 (line in Coconut source)
    return Get.__fail__("not UTF-8") if text.error else Get.__pure__(text.result)  #124 (line in Coconut source)


#: getStr :: Get Text

getStr: Get[str] = _get_str()  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: getBin :: Get ByteString
getBin: Get[bytes] = _bin_size.__bind__(getByteString)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)

@do  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
async def _times(  #135 (line in Coconut source)
    n: int,  #136 (line in Coconut source)
    get: Get[_coconut_typevar_A_0],  #137 (line in Coconut source)
    found: T.Any=()  #138 (line in Coconut source)
    ) -> Get[T.List[_coconut_typevar_A_0]]:  #139 (line in Coconut source)
    """That many, which are in a linked list, from the last, until all of them are there."""  #140 (line in Coconut source)
    if n == 0:  #141 (line in Coconut source)
        return Get.__pure__(list(unfold(lambda cell: cell or None, found))[::-1])  #142 (line in Coconut source)
    x = await get  #143 (line in Coconut source)
    return _times(n - 1, get, (x, found))  #144 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def getArray(get: Get[_coconut_typevar_A_1]) -> Get[T.List[_coconut_typevar_A_1]]:  #147 (line in Coconut source)
    """getArray :: Get a -> Get (Vector a)"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(_array_size.__bind__)(_coconut_complex_partial(_times, {1: get}, 2, ()))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getArray)  #147 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def getMap(getKey: Get[_coconut_typevar_A_2], getValue: Get[_coconut_typevar_B_0]) -> Get[T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_0])]]:  #152 (line in Coconut source)
    """getMap :: Get a -> Get b -> Get (Vector (a, b))"""  #153 (line in Coconut source)
    return _coconut_tail_call_of(_map_size.__bind__)(_coconut_complex_partial(_times, {1: liftA2((_coconut_comma_op), getKey, getValue)}, 2, ()))  #154 (line in Coconut source)


#: getExt :: Get (Word8, ByteString)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMap)  #152 (line in Coconut source)


getExt: Get[(_coconut.typing.Tuple[int, bytes])] = _ext_size.__bind__(  #158 (line in Coconut source)
    lambda n: liftA2((_coconut_comma_op), getWord8, getByteString(n)))  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "getNil",  #164 (line in Coconut source)
    "getBool",  #165 (line in Coconut source)
    "getInt",  #166 (line in Coconut source)
    "getWord",  #167 (line in Coconut source)
    "getInt64",  #168 (line in Coconut source)
    "getWord64",  #169 (line in Coconut source)
    "getFloat",  #170 (line in Coconut source)
    "getDouble",  #171 (line in Coconut source)
    "getStr",  #172 (line in Coconut source)
    "getBin",  #173 (line in Coconut source)
    "getArray",  #174 (line in Coconut source)
    "getMap",  #175 (line in Coconut source)
    "getExt"]  #176 (line in Coconut source)
