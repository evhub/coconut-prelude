#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ac6a1bd

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Proto3/Wire/Encode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Wire.Encode (the proto3-wire package): messages in the format of Protocol
Buffers, as bytes that are put together with `<>` or `+`. It's meant to be
imported qualified:

    import prelude.Proto3.Wire.Encode as Encode

    Encode.text(1, "testing") + Encode.uint64(2, 42)

The numbers of fields should be in order, which isn't checked.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import builtins as _builtins  #13 (line in Coconut source)
from struct import pack as _pack  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.Proto3.Wire.Class import fromProtoEnum  #17 (line in Coconut source)
from prelude.Proto3.Wire.Types import FieldNumber  #18 (line in Coconut source)
from prelude.Proto3.Wire.Types import WireType  #18 (line in Coconut source)

# (Haskell's is built from its end, so that the length of what's inside is known
# before it's written)
if TYPE_CHECKING:  #22 (line in Coconut source)
    MessageBuilder = _coconut.TypeAliasType("MessageBuilder", 'bytes')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    MessageBuilder = _coconut_type_alias('MessageBuilder', 'bytes', _coconut.globals())  #22 (line in Coconut source)



def toLazyByteString(message: MessageBuilder) -> bytes:  #25 (line in Coconut source)
    """
    toLazyByteString :: MessageBuilder -> ByteString
    """  #28 (line in Coconut source)
    return message  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyByteString)  #25 (line in Coconut source)


def unsafeFromByteString(bs: bytes) -> MessageBuilder:  #32 (line in Coconut source)
    """
    unsafeFromByteString :: ByteString -> MessageBuilder
    -- it has to be a message, or some of its fields
    """  #36 (line in Coconut source)
    return bs  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromByteString)  #32 (line in Coconut source)


def messageLength(message: MessageBuilder) -> int:  #40 (line in Coconut source)
    """
    messageLength :: MessageBuilder -> Word
    """  #43 (line in Coconut source)
    return len(message)  #44 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageLength)  #40 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def varint(n: int) -> bytes:  #50 (line in Coconut source)
        """A number of up to 64 bits in groups of seven of them, the lowest ones first."""  #50 (line in Coconut source)

        if 0 <= n < 128:  #53 (line in Coconut source)
            return bytes((n,))  #53 (line in Coconut source)
        return _groups(b"", int(n) & 0xffffffffffffffff)  #54 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'bytes'})  #50 (line in Coconut source)
    def varint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """A number of up to 64 bits in groups of seven of them, the lowest ones first."""  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #53 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                n = _coconut_match_set_name_n  #53 (line in Coconut source)
                if 0 <= n < 128:  #53 (line in Coconut source)

                    return bytes((n,))  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #54 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                n = _coconut_match_set_name_n  #54 (line in Coconut source)

                return _coconut_tail_call_of(_groups)(b"", int(n) & 0xffffffffffffffff)  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def varint', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def _groups(before: bytes, n: int) -> bytes:  #57 (line in Coconut source)
    while True:  #57 (line in Coconut source)
        if n < 128:  #58 (line in Coconut source)
            return before + bytes((n,))  #58 (line in Coconut source)
        try:  #59 (line in Coconut source)
            _coconut_tre_check_0 = _groups is _coconut_recursive_func_0  #59 (line in Coconut source)
        except _coconut.NameError:  #59 (line in Coconut source)
            _coconut_tre_check_0 = False  #59 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
            (before, n,) = (before + bytes((n & 127 | 128,)), n >> 7,)  #59 (line in Coconut source)
            continue  #59 (line in Coconut source)
        else:  #59 (line in Coconut source)
            return _coconut_tail_call_of(_groups)(before + bytes((n & 127 | 128,)), n >> 7)  #59 (line in Coconut source)
        return None  #57 (line in Coconut source)


_coconut_recursive_func_0 = _groups  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #57 (line in Coconut source)


def zigZagEncode(n: int) -> int:  #63 (line in Coconut source)
    """
    zigZagEncode :: (Num a, FiniteBits a) => a -> a
    -- small numbers from small ones, also if they're negative
    """  #67 (line in Coconut source)
    return n * 2 if n >= 0 else -2 * n - 1  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zigZagEncode)  #63 (line in Coconut source)


_WIRE_TYPES: T.Dict[WireType, int] = {  #71 (line in Coconut source)
    "Varint": 0, "Fixed64": 1, "LengthDelimited": 2, "Fixed32": 5}  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def fieldHeader(num: FieldNumber, wire_type: WireType) -> MessageBuilder:  #76 (line in Coconut source)
    """
    fieldHeader :: FieldNumber -> WireType -> MessageBuilder
    -- what's before each field's value
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(varint)(num << 3 | _WIRE_TYPES[wire_type])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldHeader)  #76 (line in Coconut source)


def in_range(bits: int, signed: _builtins.bool, n: int) -> int:  #84 (line in Coconut source)
    """A number as an int, if it has at most so many bits."""  #85 (line in Coconut source)
    low = -(1 << (bits - 1)) if signed else 0  #86 (line in Coconut source)
    if not low <= n < low + (1 << bits):  #87 (line in Coconut source)
        raise OverflowError(f"{n} doesn't fit into {bits} bits")  #88 (line in Coconut source)
    return int(n)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_range)  #84 (line in Coconut source)


def _varint_field(  #92 (line in Coconut source)
    bits: int,  #93 (line in Coconut source)
    signed: _builtins.bool,  #94 (line in Coconut source)
    num: FieldNumber,  #95 (line in Coconut source)
    n: int  #96 (line in Coconut source)
    ) -> MessageBuilder:  #97 (line in Coconut source)
    return fieldHeader(num, "Varint") + varint(in_range(bits, signed, n))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_varint_field)  #92 (line in Coconut source)


def _zigzag_field(bits: int, num: FieldNumber, n: int) -> MessageBuilder:  #101 (line in Coconut source)
    return fieldHeader(num, "Varint") + varint(zigZagEncode(in_range(bits, True, n)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zigzag_field)  #101 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def int32(num: FieldNumber, n: int) -> MessageBuilder:  #105 (line in Coconut source)
    """
    int32 :: FieldNumber -> Int32 -> MessageBuilder
    -- a negative one takes ten bytes, which sint32's don't
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_varint_field)(32, True, num, n)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int32)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def int64(num: FieldNumber, n: int) -> MessageBuilder:  #113 (line in Coconut source)
    """
    int64 :: FieldNumber -> Int64 -> MessageBuilder
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_varint_field)(64, True, num, n)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(int64)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def uint32(num: FieldNumber, n: int) -> MessageBuilder:  #120 (line in Coconut source)
    """
    uint32 :: FieldNumber -> Word32 -> MessageBuilder
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_varint_field)(32, False, num, n)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uint32)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def uint64(num: FieldNumber, n: int) -> MessageBuilder:  #127 (line in Coconut source)
    """
    uint64 :: FieldNumber -> Word64 -> MessageBuilder
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_varint_field)(64, False, num, n)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uint64)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def sint32(num: FieldNumber, n: int) -> MessageBuilder:  #134 (line in Coconut source)
    """
    sint32 :: FieldNumber -> Int32 -> MessageBuilder
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_zigzag_field)(32, num, n)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sint32)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def sint64(num: FieldNumber, n: int) -> MessageBuilder:  #141 (line in Coconut source)
    """
    sint64 :: FieldNumber -> Int64 -> MessageBuilder
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_zigzag_field)(64, num, n)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sint64)  #141 (line in Coconut source)


def fixed32(num: FieldNumber, n: int) -> MessageBuilder:  #148 (line in Coconut source)
    """
    fixed32 :: FieldNumber -> Word32 -> MessageBuilder
    """  #151 (line in Coconut source)
    return fieldHeader(num, "Fixed32") + _pack("<I", in_range(32, False, n))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed32)  #148 (line in Coconut source)


def fixed64(num: FieldNumber, n: int) -> MessageBuilder:  #155 (line in Coconut source)
    """
    fixed64 :: FieldNumber -> Word64 -> MessageBuilder
    """  #158 (line in Coconut source)
    return fieldHeader(num, "Fixed64") + _pack("<Q", in_range(64, False, n))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed64)  #155 (line in Coconut source)


def sfixed32(num: FieldNumber, n: int) -> MessageBuilder:  #162 (line in Coconut source)
    """
    sfixed32 :: FieldNumber -> Int32 -> MessageBuilder
    """  #165 (line in Coconut source)
    return fieldHeader(num, "Fixed32") + _pack("<i", in_range(32, True, n))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfixed32)  #162 (line in Coconut source)


def sfixed64(num: FieldNumber, n: int) -> MessageBuilder:  #169 (line in Coconut source)
    """
    sfixed64 :: FieldNumber -> Int64 -> MessageBuilder
    """  #172 (line in Coconut source)
    return fieldHeader(num, "Fixed64") + _pack("<q", in_range(64, True, n))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfixed64)  #169 (line in Coconut source)


def float(num: FieldNumber, x: T.Any) -> MessageBuilder:  #176 (line in Coconut source)
    """
    float :: FieldNumber -> Float -> MessageBuilder
    """  #179 (line in Coconut source)
    return fieldHeader(num, "Fixed32") + _pack("<f", x)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(float)  #176 (line in Coconut source)


def double(num: FieldNumber, x: T.Any) -> MessageBuilder:  #183 (line in Coconut source)
    """
    double :: FieldNumber -> Double -> MessageBuilder
    """  #186 (line in Coconut source)
    return fieldHeader(num, "Fixed64") + _pack("<d", x)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def enum(num: FieldNumber, x: T.Any) -> MessageBuilder:  #190 (line in Coconut source)
    """
    enum :: ProtoEnum e => FieldNumber -> e -> MessageBuilder
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(int32)(num, fromProtoEnum(x))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #190 (line in Coconut source)


def bool(num: FieldNumber, x: T.Any) -> MessageBuilder:  #197 (line in Coconut source)
    """
    bool :: FieldNumber -> Bool -> MessageBuilder
    """  #200 (line in Coconut source)
    return fieldHeader(num, "Varint") + (b"\1" if x else b"\0")  #201 (line in Coconut source)


# Bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #197 (line in Coconut source)


def byteString(num: FieldNumber, bs: T.Any) -> MessageBuilder:  #207 (line in Coconut source)
    """
    byteString :: FieldNumber -> ByteString -> MessageBuilder
    """  #210 (line in Coconut source)
    return fieldHeader(num, "LengthDelimited") + varint(len(bs)) + bs  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def bytesIfNonempty(num: FieldNumber, bs: T.Any) -> MessageBuilder:  #214 (line in Coconut source)
    """
    bytesIfNonempty :: FieldNumber -> BuildR -> MessageBuilder
    """  #217 (line in Coconut source)
    if bs:  #218 (line in Coconut source)
        return _coconut_tail_call_of(byteString)(num, bs)  #218 (line in Coconut source)
    return b""  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bytesIfNonempty)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def text(num: FieldNumber, s: str) -> MessageBuilder:  #221 (line in Coconut source)
    """
    text :: FieldNumber -> Text -> MessageBuilder
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(num, s.encode("utf-8"))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def embedded(num: FieldNumber, message: MessageBuilder) -> MessageBuilder:  #228 (line in Coconut source)
    """
    embedded :: FieldNumber -> MessageBuilder -> MessageBuilder
    -- a message inside of another one
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(num, message)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedded)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def embeddedIfNonempty(num: FieldNumber, message: MessageBuilder) -> MessageBuilder:  #236 (line in Coconut source)
    """
    embeddedIfNonempty :: FieldNumber -> MessageBuilder -> MessageBuilder
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(bytesIfNonempty)(num, message)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embeddedIfNonempty)  #236 (line in Coconut source)


def repeatedMessageBuilder(messages: _coconut.typing.Iterable[MessageBuilder]) -> MessageBuilder:  #243 (line in Coconut source)
    """
    repeatedMessageBuilder :: ToRepeated c MessageBuilder => c -> MessageBuilder
    """  #246 (line in Coconut source)
    return b"".join(messages)  #247 (line in Coconut source)


# Many in one field:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedMessageBuilder)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _packed(each: _coconut.typing.Callable[[T.Any], bytes], num: FieldNumber, xs: _coconut.typing.Iterable[T.Any]) -> MessageBuilder:  #253 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(num, b"".join([each(x) for x in xs]))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #253 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def packedVarints(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #257 (line in Coconut source)
    """
    packedVarints :: Foldable f => FieldNumber -> f Word64 -> MessageBuilder
    -- also of negative numbers, as int32 and int64 have them
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(varint, num, ns)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedVarints)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def packedZigZags(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #265 (line in Coconut source)
    """
    packedSInt64R :: ToRepeated c Int64 => FieldNumber -> c -> MessageBuilder
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_base_compose(zigZagEncode, (varint, 0, False)), num, ns)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedZigZags)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def packedBools(num: FieldNumber, xs: _coconut.typing.Iterable[T.Any]) -> MessageBuilder:  #272 (line in Coconut source)
    """
    packedBoolsR :: ToRepeated c Bool => FieldNumber -> c -> MessageBuilder
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(lambda x: b"\1" if x else b"\0", num, xs)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedBools)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def packedFixed32(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #279 (line in Coconut source)
    """
    packedFixed32 :: Foldable f => FieldNumber -> f Word32 -> MessageBuilder
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<I"), num, ns)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedFixed32)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def packedFixed64(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #286 (line in Coconut source)
    """
    packedFixed64 :: Foldable f => FieldNumber -> f Word64 -> MessageBuilder
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<Q"), num, ns)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedFixed64)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def packedSFixed32(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #293 (line in Coconut source)
    """
    packedSFixed32R :: ToRepeated c Int32 => FieldNumber -> c -> MessageBuilder
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<i"), num, ns)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedSFixed32)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def packedSFixed64(num: FieldNumber, ns: _coconut.typing.Iterable[int]) -> MessageBuilder:  #300 (line in Coconut source)
    """
    packedSFixed64R :: ToRepeated c Int64 => FieldNumber -> c -> MessageBuilder
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<q"), num, ns)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedSFixed64)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def packedFloats(num: FieldNumber, xs: _coconut.typing.Iterable[T.Any]) -> MessageBuilder:  #307 (line in Coconut source)
    """
    packedFloats :: Foldable f => FieldNumber -> f Float -> MessageBuilder
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<f"), num, xs)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedFloats)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def packedDoubles(num: FieldNumber, xs: _coconut.typing.Iterable[T.Any]) -> MessageBuilder:  #314 (line in Coconut source)
    """
    packedDoubles :: Foldable f => FieldNumber -> f Double -> MessageBuilder
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_packed)(_coconut_partial(_pack, "<d"), num, xs)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packedDoubles)  #314 (line in Coconut source)


__all__ = [  #321 (line in Coconut source)
    "MessageBuilder",  #322 (line in Coconut source)
    "toLazyByteString",  #323 (line in Coconut source)
    "unsafeFromByteString",  #324 (line in Coconut source)
    "messageLength",  #325 (line in Coconut source)
    "varint",  #326 (line in Coconut source)
    "zigZagEncode",  #327 (line in Coconut source)
    "fieldHeader",  #328 (line in Coconut source)
    "in_range",  #329 (line in Coconut source)
    "int32",  #330 (line in Coconut source)
    "int64",  #331 (line in Coconut source)
    "uint32",  #332 (line in Coconut source)
    "uint64",  #333 (line in Coconut source)
    "sint32",  #334 (line in Coconut source)
    "sint64",  #335 (line in Coconut source)
    "fixed32",  #336 (line in Coconut source)
    "fixed64",  #337 (line in Coconut source)
    "sfixed32",  #338 (line in Coconut source)
    "sfixed64",  #339 (line in Coconut source)
    "float",  #340 (line in Coconut source)
    "double",  #341 (line in Coconut source)
    "enum",  #342 (line in Coconut source)
    "bool",  #343 (line in Coconut source)
    "byteString",  #344 (line in Coconut source)
    "bytesIfNonempty",  #345 (line in Coconut source)
    "text",  #346 (line in Coconut source)
    "embedded",  #347 (line in Coconut source)
    "embeddedIfNonempty",  #348 (line in Coconut source)
    "repeatedMessageBuilder",  #349 (line in Coconut source)
    "packedVarints",  #350 (line in Coconut source)
    "packedZigZags",  #351 (line in Coconut source)
    "packedBools",  #352 (line in Coconut source)
    "packedFixed32",  #353 (line in Coconut source)
    "packedFixed64",  #354 (line in Coconut source)
    "packedSFixed32",  #355 (line in Coconut source)
    "packedSFixed64",  #356 (line in Coconut source)
    "packedFloats",  #357 (line in Coconut source)
    "packedDoubles"]  #358 (line in Coconut source)
