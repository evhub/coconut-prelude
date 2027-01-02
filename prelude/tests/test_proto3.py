#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3da11160

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_proto3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Protocol Buffers (Proto3.Wire and Proto3.Suite)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import json  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Int import Int32 as IntOf32  #11 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #12 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #12 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #12 (line in Coconut source)
import prelude.Proto3.Suite.DotProto as D  #13 (line in Coconut source)
from prelude.Network.GRPC.Common import ClientStreaming  #14 (line in Coconut source)
from prelude.Network.GRPC.Common import ServerStreaming  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import CompileArgs  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import CompileError  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProto  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProtoFile  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProtoFileOrDie  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import moduleName  #15 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import typeLikeName  #15 (line in Coconut source)
import prelude.Proto3.Suite.JSONPB as J  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Proto3.Suite")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Proto3.Suite import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Proto3.Wire.Class import toProtoEnumMay  #26 (line in Coconut source)
import prelude.Proto3.Wire.Decode as Decode  #27 (line in Coconut source)
import prelude.Proto3.Wire.Encode as Encode  #28 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #29 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #29 (line in Coconut source)
from prelude.tests.helpers import compiled  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)


# Proto3.Wire:


_ENCODED: T.List[(_coconut.typing.Tuple[str, bytes, bytes])] = [  #36 (line in Coconut source)
    # (from the documentation of Haskell's)
    ("int32", Encode.int32(1, 42), b"\b*"),  #38 (line in Coconut source)
    ("int64", Encode.int64(1, -42), b"\b\xd6\xff\xff\xff\xff\xff\xff\xff\xff\x01"),  #39 (line in Coconut source)
    ("uint32", Encode.uint32(1, 42), b"\b*"),  #40 (line in Coconut source)
    ("sint32", Encode.sint32(1, -42), b"\bS"),  #41 (line in Coconut source)
    ("sint32 max", Encode.sint32(1, 2**31 - 1), b"\b\xfe\xff\xff\xff\x0f"),  #42 (line in Coconut source)
    ("sint32 min", Encode.sint32(1, -(2**31)), b"\b\xff\xff\xff\xff\x0f"),  #43 (line in Coconut source)
    ("sint64 min", Encode.sint64(1, -(2**63)), b"\b" + b"\xff" * 9 + b"\x01"),  #44 (line in Coconut source)
    ("fixed32", Encode.fixed32(1, 42), b"\r*\0\0\0"),  #45 (line in Coconut source)
    ("fixed64", Encode.fixed64(1, 42), b"\t*\0\0\0\0\0\0\0"),  #46 (line in Coconut source)
    ("sfixed32", Encode.sfixed32(1, -2), b"\r\xfe\xff\xff\xff"),  #47 (line in Coconut source)
    ("sfixed64", Encode.sfixed64(1, -42), b"\t\xd6\xff\xff\xff\xff\xff\xff\xff"),  #48 (line in Coconut source)
    ("float", Encode.float(1, 3.14), b"\r\xc3\xf5H@"),  #49 (line in Coconut source)
    ("double", Encode.double(1, 3.14), b"\t\x1f\x85\xebQ\xb8\x1e\t@"),  #50 (line in Coconut source)
    ("bool", Encode.bool(1, True), b"\b\x01"),  #51 (line in Coconut source)
    ("text", Encode.text(1, "testing"), b"\n\atesting"),  #52 (line in Coconut source)
    ("nothing", Encode.bytesIfNonempty(1, b""), b""),  #53 (line in Coconut source)
    ("embedded", Encode.embedded(1, b""), b"\n\0"),  #54 (line in Coconut source)
    ("nothing embedded", Encode.embeddedIfNonempty(1, b""), b""), (  #55 (line in Coconut source)
        "two embedded",  #57 (line in Coconut source)
        Encode.embedded(  #58 (line in Coconut source)
            1, Encode.text(1, "this message") + Encode.text(2, " is embedded")),  #59 (line in Coconut source)
        b"\n\x1c\n\fthis message\x12\f is embedded"), (  #61 (line in Coconut source)
        "two in a list",  #64 (line in Coconut source)
        Encode.repeatedMessageBuilder([Encode.bool(1, True), Encode.int32(2, 42)]),  #65 (line in Coconut source)
        b"\b\x01\x10*"),  #66 (line in Coconut source)
    ("packed", Encode.packedVarints(1, [42, -42]), b"\n\v*\xd6" + b"\xff" * 8 + b"\x01"), (  #68 (line in Coconut source)
        "packed zigzags",  #70 (line in Coconut source)
        Encode.packedZigZags(1, [-42, 2**31 - 1, -(2**31)]),  #71 (line in Coconut source)
        b"\n\vS\xfe\xff\xff\xff\x0f\xff\xff\xff\xff\x0f"),  #72 (line in Coconut source)
    ("packed bools", Encode.packedBools(1, [True, False]), b"\n\x02\x01\0"),  #74 (line in Coconut source)
    ("packed fixed32", Encode.packedFixed32(1, [1, 2]), b"\n\b\x01\0\0\0\x02\0\0\0"),  #75 (line in Coconut source)
    ("packed fixed64", Encode.packedFixed64(1, [1,]), b"\n\b\x01\0\0\0\0\0\0\0"),  #76 (line in Coconut source)
    ("packed sfixed32", Encode.packedSFixed32(1, [-2,]), b"\n\x04\xfe\xff\xff\xff"),  #77 (line in Coconut source)
    ("packed sfixed64", Encode.packedSFixed64(1, [-2,]), b"\n\b\xfe" + b"\xff" * 7),  #78 (line in Coconut source)
    ("packed floats", Encode.packedFloats(1, [1, 2]), b"\n\b\0\0\x80?\0\0\0@"),  #79 (line in Coconut source)
    ("packed doubles", Encode.packedDoubles(1, [2,]), b"\n\b\0\0\0\0\0\0\0@")]  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@pytest.mark.parametrize("name, got, expected", _ENCODED)  #84 (line in Coconut source)
@_coconut_lazy_annotated  #85 (line in Coconut source)
def test_encode(name, got, expected) -> None:  #85 (line in Coconut source)
    assert got == expected, TYPE_CHECKING or _coconut_assert_msg('got == expected', 'got', got, 'expected', expected)  #86 (line in Coconut source)



def test_encode_checks_ranges() -> None:  #89 (line in Coconut source)
    thunks: T.List[_coconut.typing.Callable[[], T.Any]] = [  #90 (line in Coconut source)
        lambda: Encode.int32(1, 2**31),  #91 (line in Coconut source)
        lambda: Encode.uint32(1, -1),  #92 (line in Coconut source)
        lambda: Encode.fixed64(1, 2**64),  #93 (line in Coconut source)
        lambda: Encode.sint64(1, 2**63)]  #94 (line in Coconut source)
    assert [type(raised(thunk)) for thunk in thunks] == [OverflowError,] * 4  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encode_checks_ranges)  #89 (line in Coconut source)


class EchoResponse(_coconut.NamedTuple("EchoResponse", [("message", 'str'), ("id", 'int')])):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('message', 'id')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        message: str  #99 (line in Coconut source)
        id: int  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, id,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'id'))  #99 (line in Coconut source)


def test_decode() -> None:  #102 (line in Coconut source)
    parser = liftA2(  #103 (line in Coconut source)
        EchoResponse,  #104 (line in Coconut source)
        (Decode.at)(Decode.one(Decode.text, ""), 1),  #105 (line in Coconut source)
        (Decode.at)(Decode.one(Decode.uint64, 0), 2))  #106 (line in Coconut source)
    echoed = Encode.text(1, "hi") + Encode.uint64(2, 7)  #108 (line in Coconut source)
    assert Decode.parse(parser, echoed) == Right(EchoResponse("hi", 7))  #109 (line in Coconut source)
    assert Decode.parse(parser, b"") == Right(EchoResponse("", 0))  #110 (line in Coconut source)
    # the last one counts:
    assert Decode.parse(parser, echoed + Encode.uint64(2, 8)) == Right(  #112 (line in Coconut source)
        EchoResponse("hi", 8))  #113 (line in Coconut source)
    assert Decode.decodeWire(echoed) == Right([  #115 (line in Coconut source)
        (1, Decode.LengthDelimitedField(b"hi")), (2, Decode.VarintField(7))])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode)  #102 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _decoded(parser: T.Any, bs: bytes) -> T.Any:  #120 (line in Coconut source)
    return _coconut_tail_call_of(Decode.parse)((Decode.at)(parser, 1), bs)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #120 (line in Coconut source)


def test_decode_fields() -> None:  #123 (line in Coconut source)
    many = Encode.int32(1, 1) + Encode.int32(1, -2)  #124 (line in Coconut source)
    assert _decoded(Decode.repeated(Decode.int32), many) == Right([1, -2])  #125 (line in Coconut source)
    assert _decoded(Decode.optional(Decode.int32), many) == Right(Just(-2))  #126 (line in Coconut source)
    assert _decoded(Decode.optional(Decode.int32), b"") == Right(nothing)  #127 (line in Coconut source)
    packed = Encode.packedVarints(1, [3, 270])  #128 (line in Coconut source)
    assert _decoded(Decode.one(Decode.packedVarints, []), packed) == Right([3, 270])  #129 (line in Coconut source)
    floats = Encode.packedFloats(1, [0.5,])  #130 (line in Coconut source)
    assert _decoded(Decode.one(Decode.packedFloats, []), floats) == Right([0.5,])  #131 (line in Coconut source)
    inner = (Decode.at)(Decode.one(Decode.int32, 0), 1)  #132 (line in Coconut source)
    twice = Encode.embedded(1, Encode.int32(1, 3)) + Encode.embedded(  #133 (line in Coconut source)
        1, Encode.int32(2, 5))  #134 (line in Coconut source)
    assert _decoded(Decode.embedded(inner), twice) == Right(Just(3))  #136 (line in Coconut source)
    assert _decoded(Decode.repeated(Decode.embedded_(inner)), twice) == Right([3, 0])  #137 (line in Coconut source)
    options = Decode.oneof(nothing, [  #138 (line in Coconut source)
        (1, Decode.optional(Decode.text)), (2, Decode.optional(Decode.text))])  #139 (line in Coconut source)
    assert Decode.parse(options, Encode.text(2, "b")) == Right(Just("b"))  #141 (line in Coconut source)
    assert Decode.parse(options, b"") == Right(nothing)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode_fields)  #123 (line in Coconut source)


def test_decode_errors() -> None:  #145 (line in Coconut source)
    wrong = _decoded(Decode.one(Decode.text, ""), Encode.int32(1, 3))  #146 (line in Coconut source)
    assert wrong == Left(Decode.WireTypeError(  #147 (line in Coconut source)
        "Wrong wiretype. Expected bytes but got VarintField(value=3)"))  #148 (line in Coconut source)
    bad = [b"\b", b"\n\x05ab", b"\r\0", b"\b" + b"\xff" * 10 + b"\x01", b"\x0b", b"\0\0"]  #150 (line in Coconut source)
    assert [  #151 (line in Coconut source)
        type(  #152 (line in Coconut source)
            T.cast(T.Any, Decode.parse((Decode.at)(Decode.one(Decode.int32, 0), 9), bs)).x)  #153 (line in Coconut source)
        for bs in bad  #155 (line in Coconut source)
        ] == [Decode.BinaryError,] * len(bad)  #156 (line in Coconut source)
    inside = _decoded(  #157 (line in Coconut source)
        Decode.embedded((Decode.at)(Decode.one(Decode.text, ""), 1)),  #158 (line in Coconut source)
        Encode.embedded(1, Encode.int32(1, 3)))  #159 (line in Coconut source)
    assert "embedded message: Wrong wiretype" in str(T.cast(T.Any, inside).x)  #161 (line in Coconut source)
    assert "UTF-8" in str(T.cast(T.Any, _decoded(  #162 (line in Coconut source)
        Decode.one(Decode.text, ""), Encode.byteString(1, b"\xff")  #163 (line in Coconut source)
        )).x)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode_errors)  #145 (line in Coconut source)


def test_fold_fields() -> None:  #167 (line in Coconut source)
    total = Decode.foldFields(  #168 (line in Coconut source)
        _coconut_frozendict({1: (Decode.int32, lambda n, acc: n + acc)}),  #169 (line in Coconut source)
        0, [  #170 (line in Coconut source)
            (1, Decode.VarintField(2)),  #172 (line in Coconut source)
            (5, Decode.VarintField(9)),  #173 (line in Coconut source)
            (1, Decode.VarintField(3))])  #174 (line in Coconut source)
    assert total == Right(5)  #177 (line in Coconut source)


# Messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold_fields)  #167 (line in Coconut source)


class _coconut_union_Suit(_coconut.union_base):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Hearts], _coconut.typing.Type[Spades], _coconut.typing.Type[Clubs]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Suit]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('Hearts', 'Spades', 'Clubs')  #183 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Suit = _coconut.class_named(_coconut_py_str('Suit'))(_coconut_union_Suit)  #183 (line in Coconut source)
class Hearts(_coconut_union_Suit, _coconut.collections.namedtuple("Hearts", ()), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ()  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)

class Spades(_coconut_union_Suit, _coconut.collections.namedtuple("Spades", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class Clubs(_coconut_union_Suit, _coconut.collections.namedtuple("Clubs", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)



if TYPE_CHECKING:  #183 (line in Coconut source)
    Suit: _coconut.typing.TypeAlias = Hearts | Spades | Clubs  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union_Suit.__union_variants__ = (Hearts, Spades, Clubs)  #183 (line in Coconut source)
    _coconut_union_Suit.__union__ = _coconut_union_Suit  #183 (line in Coconut source)
    Suit = _coconut_union_Suit  #183 (line in Coconut source)

@protoNamed("gap", symbols=["NONE", "THREE"], values=[0, 3])  #189 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Gap'))  #190 (line in Coconut source)
class _coconut_union_Gap(_coconut.union_base):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Gap0], _coconut.typing.Type[Gap3]], ...]]'  #190 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Gap]]'  #190 (line in Coconut source)
    else:  #190 (line in Coconut source)
        _coconut_union_variants = ('Gap0', 'Gap3')  #190 (line in Coconut source)
class Gap0(_coconut_union_Gap, _coconut.collections.namedtuple("Gap0", ()), _coconut.union_variant):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ()  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)

class Gap3(_coconut_union_Gap, _coconut.collections.namedtuple("Gap3", ()), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ()  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)



if TYPE_CHECKING:  #190 (line in Coconut source)
    Gap: _coconut.typing.TypeAlias = Gap0 | Gap3  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    _coconut_union_Gap.__union_variants__ = (Gap0, Gap3)  #190 (line in Coconut source)
    _coconut_union_Gap.__union__ = _coconut_union_Gap  #190 (line in Coconut source)
    Gap = _coconut_union_Gap  #190 (line in Coconut source)

class Inner(_coconut.NamedTuple("Inner", [("name", 'str'), ("level", 'sint32'), ("kids", '_coconut.typing.Sequence[Inner]')])):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('name', 'level', 'kids')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        name: str  #195 (line in Coconut source)
        level: sint32  #195 (line in Coconut source)
        kids: _coconut.typing.Sequence[Inner]  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, level, kids,) = _coconut.data_field_getters(3)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'level', 'kids'))  #195 (line in Coconut source)


class _coconut_union_Contact(_coconut.union_base):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Email], _coconut.typing.Type[Who], _coconut.typing.Type[Number]], ...]]'  #198 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Contact]]'  #198 (line in Coconut source)
    else:  #198 (line in Coconut source)
        _coconut_union_variants = ('Email', 'Who', 'Number')  #198 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Contact = _coconut.class_named(_coconut_py_str('Contact'))(_coconut_union_Contact)  #198 (line in Coconut source)
class Email(_coconut_union_Contact, _coconut.NamedTuple("Email", [("email", 'str')]), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('email',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        email: str  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (email,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('email',))  #199 (line in Coconut source)
class Who(_coconut_union_Contact, _coconut.NamedTuple("Who", [("who", 'Inner')]), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('who',)  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        who: Inner  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (who,) = _coconut.data_field_getters(1)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('who',))  #200 (line in Coconut source)
class Number(_coconut_union_Contact, _coconut.NamedTuple("Number", [("number", 'int')]), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('number',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        number: int  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #201 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    Contact: _coconut.typing.TypeAlias = Email | Who | Number  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    _coconut_union_Contact.__union_variants__ = (Email, Who, Number)  #198 (line in Coconut source)
    _coconut_union_Contact.__union__ = _coconut_union_Contact  #198 (line in Coconut source)
    Contact = _coconut_union_Contact  #198 (line in Coconut source)

class Everything(_coconut.NamedTuple("Everything", [("a", 'int32'), ("b", 'int'), ("c", 'uint32'), ("d", 'uint64'), ("e", 'sint32'), ("f", 'sint64'), ("g", 'fixed32'), ("h", 'fixed64'), ("i", 'sfixed32'), ("j", 'sfixed64'), ("k", 'float32'), ("l", 'float'), ("m", 'bool'), ("n", 'str'), ("o", 'bytes'), ("p", 'Suit'), ("q", '_coconut.typing.Optional[int32]'), ("r", '_coconut.typing.Sequence[sint64]'), ("s", '_coconut.typing.Sequence[str]'), ("t", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]]'), ("u", '_coconut.typing.Sequence[Suit]'), ("v", 'T.Mapping[str, Inner]'), ("w", '_coconut.typing.Optional[Inner]'), ("x", '_coconut.typing.Optional[Contact]'), ("y", '_coconut.typing.Optional[UTCTime]'), ("z", '_coconut.typing.Optional[NominalDiffTime]'), ("aa", 'StringValue'), ("bb", 'Int32Value'), ("cc", '_coconut.typing.Sequence[float32]'), ("dd", 'T.Mapping[int32, Suit]')])):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'aa', 'bb', 'cc', 'dd')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        a: int32  #204 (line in Coconut source)
        b: int  #204 (line in Coconut source)
        c: uint32  #204 (line in Coconut source)
        d: uint64  #204 (line in Coconut source)
        e: sint32  #204 (line in Coconut source)
        f: sint64  #204 (line in Coconut source)
        g: fixed32  #204 (line in Coconut source)
        h: fixed64  #204 (line in Coconut source)
        i: sfixed32  #204 (line in Coconut source)
        j: sfixed64  #204 (line in Coconut source)
        k: float32  #204 (line in Coconut source)
        l: float  #204 (line in Coconut source)
        m: bool  #204 (line in Coconut source)
        n: str  #204 (line in Coconut source)
        o: bytes  #204 (line in Coconut source)
        p: Suit  #204 (line in Coconut source)
        q: _coconut.typing.Optional[int32]  #204 (line in Coconut source)
        r: _coconut.typing.Sequence[sint64]  #204 (line in Coconut source)
        s: _coconut.typing.Sequence[str]  #204 (line in Coconut source)
        t: T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]  #204 (line in Coconut source)
        u: _coconut.typing.Sequence[Suit]  #204 (line in Coconut source)
        v: T.Mapping[str, Inner]  #204 (line in Coconut source)
        w: _coconut.typing.Optional[Inner]  #204 (line in Coconut source)
        x: _coconut.typing.Optional[Contact]  #204 (line in Coconut source)
        y: _coconut.typing.Optional[UTCTime]  #204 (line in Coconut source)
        z: _coconut.typing.Optional[NominalDiffTime]  #204 (line in Coconut source)
        aa: StringValue  #204 (line in Coconut source)
        bb: Int32Value  #204 (line in Coconut source)
        cc: _coconut.typing.Sequence[float32]  #204 (line in Coconut source)
        dd: T.Mapping[int32, Suit]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, t, u, v, w, x, y, z, aa, bb, cc, dd,) = _coconut.data_field_getters(30)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'aa', 'bb', 'cc', 'dd'))  #204 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def moment(nanos: int) -> UTCTime:  #238 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(NominalDiffTime(nanos * 1000))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moment)  #238 (line in Coconut source)


_FULL = Everything(  #241 (line in Coconut source)
    -1,  #242 (line in Coconut source)
    2**40,  #243 (line in Coconut source)
    3,  #244 (line in Coconut source)
    2**64 - 1,  #245 (line in Coconut source)
    -5,  #246 (line in Coconut source)
    -6,  #247 (line in Coconut source)
    7,  #248 (line in Coconut source)
    8,  #249 (line in Coconut source)
    -9,  #250 (line in Coconut source)
    -10,  #251 (line in Coconut source)
    0.1,  #252 (line in Coconut source)
    12.5,  #253 (line in Coconut source)
    True,  #254 (line in Coconut source)
    "né",  #255 (line in Coconut source)
    b"\xff\0",  #256 (line in Coconut source)
    Spades(),  #257 (line in Coconut source)
    0, [-1, 1], ["", "a"], [1, -1], [Clubs(), Hearts()], {"k": Inner("", 0, [])},  #258 (line in Coconut source)
    Inner("w", -3, [Inner("x", 0, []),]), Who(Inner("me", 1, [])),  #259 (line in Coconut source)
    moment(1709209800500000000), NominalDiffTime(-1500000000 * 1000), "", 5, [1.5, -0.0],  #260 (line in Coconut source)
    {0: Spades()})  #261 (line in Coconut source)
# (made by Google's implementation, of the same message)
_FULL_BYTES = bytes.fromhex(  #264 (line in Coconut source)
    "08ffffffffffffffffff0110808080808020180320ffffffffffffffffff012809300b3d07000000"  #265 (line in Coconut source)
    + "4108000000000000004df7ffffff51f6ffffffffffffff5dcdcccc3d610000000000002940680172"  #266 (line in Coconut source)
    + "036ec3a97a02ff0080010188010092010201029a01009a010161a00101a001ffffffffffffffffff"  #267 (line in Coconut source)
    + "01aa01020200b201050a016b1200ba010a0a017710051a030a0178ca01060a026d651002da010c08"  #268 (line in Coconut source)
    + "c8f181af061080cab5ee01e2011608ffffffffffffffffff011080b6ca91feffffffff01ea0100f2"  #269 (line in Coconut source)
    + "01020805fa01080000c03f0000008082020408001001")  #270 (line in Coconut source)
_FULL_JSON = r"""{
 "a": -1,
 "b": "1099511627776",
 "c": 3,
 "d": "18446744073709551615",
 "e": -5,
 "f": "-6",
 "g": 7,
 "h": "8",
 "i": -9,
 "j": "-10",
 "k": 0.1,
 "l": 12.5,
 "m": true,
 "n": "né",
 "o": "/wA=",
 "p": "Spades",
 "q": 0,
 "r": [
  "-1",
  "1"
 ],
 "s": [
  "",
  "a"
 ],
 "t": [
  1,
  -1
 ],
 "u": [
  "Clubs",
  "Hearts"
 ],
 "v": {
  "k": {}
 },
 "w": {
  "name": "w",
  "level": -3,
  "kids": [
   {
    "name": "x"
   }
  ]
 },
 "who": {
  "name": "me",
  "level": 1
 },
 "y": "2024-02-29T12:30:00.500Z",
 "z": "-1.500s",
 "aa": "",
 "bb": 5,
 "cc": [
  1.5,
  -0.0
 ],
 "dd": {
  "0": "Spades"
 }
}"""  #333 (line in Coconut source)


def test_everything() -> None:  #336 (line in Coconut source)
    assert toLazyByteString(_FULL) == _FULL_BYTES  #337 (line in Coconut source)
    back = T.cast(Everything, T.cast(T.Any, fromByteString(Everything, _FULL_BYTES)).x)  #338 (line in Coconut source)
    assert back.k != 0.1 and abs(back.k - 0.1) < 1e-7  #339 (line in Coconut source)
    assert back._replace(k=0.1) == _FULL  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_everything)  #336 (line in Coconut source)


def test_defaults() -> None:  #343 (line in Coconut source)
    zero = def_(Everything)  #344 (line in Coconut source)
    assert toLazyByteString(zero) == b""  #345 (line in Coconut source)
    assert fromByteString(Everything, b"") == Right(zero)  #346 (line in Coconut source)
    assert (zero.a, zero.n, zero.p, zero.q, zero.r, zero.v) == (  #347 (line in Coconut source)
        0,  #348 (line in Coconut source)
        "",  #349 (line in Coconut source)
        Hearts(),  #350 (line in Coconut source)
        None, [], {})  #351 (line in Coconut source)
    assert zero.x is None and zero.aa is None  #355 (line in Coconut source)
    assert [isDefault(x) for x in (0, 1, "", -0.0, False, b"a")] == [  #356 (line in Coconut source)
        True, False, True, False, True, False]  #357 (line in Coconut source)
    # what was sent although it's a default is still there, if it's optional:
    sent = zero._replace(q=0, w=Inner("", 0, []), x=Number(0))  #360 (line in Coconut source)
    assert fromByteString(Everything, toLazyByteString(sent)) == Right(sent)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults)  #343 (line in Coconut source)


class Trivial(_coconut.NamedTuple("Trivial", [("trivialField", 'int32')])):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('trivialField',)  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        trivialField: int32  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trivialField,) = _coconut.data_field_getters(1)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trivialField',))  #364 (line in Coconut source)
class MultipleFields(_coconut.NamedTuple("MultipleFields", [("a", 'float'), ("b", 'float32'), ("c", 'int32'), ("d", 'int'), ("e", 'str'), ("f", 'bool')])):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        a: float  #365 (line in Coconut source)
        b: float32  #365 (line in Coconut source)
        c: int32  #365 (line in Coconut source)
        d: int  #365 (line in Coconut source)
        e: str  #365 (line in Coconut source)
        f: bool  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f,) = _coconut.data_field_getters(6)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f'))  #365 (line in Coconut source)
class SignedInts(_coconut.NamedTuple("SignedInts", [("a", 'sint32'), ("b", 'sint64')])):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('a', 'b')  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        a: sint32  #366 (line in Coconut source)
        b: sint64  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #366 (line in Coconut source)


class Nested_(_coconut.NamedTuple("Nested_", [("name", 'str'), ("n", 'int32'), ("packed", '_coconut.typing.Sequence[int32]'), ("unpacked", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]]')])):  #369 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('name', 'n', 'packed', 'unpacked')  #369 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        name: str  #369 (line in Coconut source)
        n: int32  #369 (line in Coconut source)
        packed: _coconut.typing.Sequence[int32]  #369 (line in Coconut source)
        unpacked: T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, n, packed, unpacked,) = _coconut.data_field_getters(4)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'n', 'packed', 'unpacked'))  #369 (line in Coconut source)


class WithNesting(_coconut.NamedTuple("WithNesting", [("nested", '_coconut.typing.Optional[Nested_]')])):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('nested',)  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        nested: _coconut.typing.Optional[Nested_]  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nested,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nested',))  #377 (line in Coconut source)
class WithNestingRepeated(_coconut.NamedTuple("WithNestingRepeated", [("nested", '_coconut.typing.Sequence[Nested_]')])):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('nested',)  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        nested: _coconut.typing.Sequence[Nested_]  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nested,) = _coconut.data_field_getters(1)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nested',))  #378 (line in Coconut source)


class _coconut_union_SomeEnum(_coconut.union_base):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    if TYPE_CHECKING:  #381 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ENUM1], _coconut.typing.Type[ENUM2], _coconut.typing.Type[ENUM3]], ...]]'  #381 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SomeEnum]]'  #381 (line in Coconut source)
    else:  #381 (line in Coconut source)
        _coconut_union_variants = ('ENUM1', 'ENUM2', 'ENUM3')  #381 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SomeEnum = _coconut.class_named(_coconut_py_str('SomeEnum'))(_coconut_union_SomeEnum)  #381 (line in Coconut source)
class ENUM1(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM1", ()), _coconut.union_variant):  #382 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ()  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

class ENUM2(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM2", ()), _coconut.union_variant):  #383 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ()  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)

class ENUM3(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM3", ()), _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ()  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)



if TYPE_CHECKING:  #381 (line in Coconut source)
    SomeEnum: _coconut.typing.TypeAlias = ENUM1 | ENUM2 | ENUM3  #381 (line in Coconut source)
else:  #381 (line in Coconut source)
    _coconut_union_SomeEnum.__union_variants__ = (ENUM1, ENUM2, ENUM3)  #381 (line in Coconut source)
    _coconut_union_SomeEnum.__union__ = _coconut_union_SomeEnum  #381 (line in Coconut source)
    SomeEnum = _coconut_union_SomeEnum  #381 (line in Coconut source)

class WithEnum(_coconut.NamedTuple("WithEnum", [("enum_", 'SomeEnum')])):  #387 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('enum_',)  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        enum_: SomeEnum  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enum_,) = _coconut.data_field_getters(1)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enum_',))  #387 (line in Coconut source)
class WithRepetition(_coconut.NamedTuple("WithRepetition", [("xs", '_coconut.typing.Sequence[int32]')])):  #388 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ('xs',)  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        xs: _coconut.typing.Sequence[int32]  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xs,) = _coconut.data_field_getters(1)  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xs',))  #388 (line in Coconut source)
class WithRepeatedSigned(_coconut.NamedTuple("WithRepeatedSigned", [("a", '_coconut.typing.Sequence[sint32]'), ("b", '_coconut.typing.Sequence[sint64]')])):  #389 (line in Coconut source)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('a', 'b')  #389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        a: _coconut.typing.Sequence[sint32]  #389 (line in Coconut source)
        b: _coconut.typing.Sequence[sint64]  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #389 (line in Coconut source)
class WithBytes(_coconut.NamedTuple("WithBytes", [("a", 'bytes'), ("b", '_coconut.typing.Sequence[bytes]')])):  #390 (line in Coconut source)
    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('a', 'b')  #390 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        a: bytes  #390 (line in Coconut source)
        b: _coconut.typing.Sequence[bytes]  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #390 (line in Coconut source)


_GOLDEN: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #393 (line in Coconut source)
    (Trivial(123), "087b"),  #394 (line in Coconut source)
    (Trivial(-1), "08ffffffffffffffffff01"), (  #395 (line in Coconut source)
        MultipleFields(1.23, -0.5, 123, 1234567890, "Hello, world!", True),  #397 (line in Coconut source)
        "09ae47e17a14aef33f15000000bf187b20d285d8cc042a0d48656c6c6f2c20776f726c64213001"),  #398 (line in Coconut source)
    (SignedInts(-42, -84), "085310a701"),  #400 (line in Coconut source)
    (WithNesting(Nested_("123abc", 123456, [], [])), "0a0c0a0631323361626310c0c407"),  #401 (line in Coconut source)
    (WithEnum(ENUM1()), ""),  #402 (line in Coconut source)
    (WithEnum(ENUM2()), "0801"),  #403 (line in Coconut source)
    (WithRepetition([1, 2, 3, 4, 5]), "0a050102030405"),  #404 (line in Coconut source)
    (WithBytes(b"abc", [b"abc", b"123"]), "0a0361626312036162631203313233"), (  #405 (line in Coconut source)
        WithNestingRepeated([  #407 (line in Coconut source)
            Nested_("123abc", 123456, [1, 2, 3, 4], [5, 6, 7, 8]),  #408 (line in Coconut source)
            Nested_("abc123", 654321, [0, 9, 8, 7], [6, 5, 4, 3])]),  #409 (line in Coconut source)
        "0a1a0a0631323361626310c0c4071a04010203042005200620072008"  #411 (line in Coconut source)
        + "0a1a0a0661626331323310f1f7271a04000908072006200520042003"), (  #412 (line in Coconut source)
        WithRepeatedSigned([  #415 (line in Coconut source)
                0,  #417 (line in Coconut source)
                -1,  #418 (line in Coconut source)
                1,  #419 (line in Coconut source)
                -2,  #420 (line in Coconut source)
                2,  #421 (line in Coconut source)
                2**30 - 1,  #422 (line in Coconut source)
                -(2**30),  #423 (line in Coconut source)
                2**30,  #424 (line in Coconut source)
                -(2**30) - 1,  #425 (line in Coconut source)
                2**31 - 1,  #426 (line in Coconut source)
                -(2**31)], [  #427 (line in Coconut source)
                0,  #430 (line in Coconut source)
                -1,  #431 (line in Coconut source)
                1,  #432 (line in Coconut source)
                -2,  #433 (line in Coconut source)
                2,  #434 (line in Coconut source)
                2**62 - 1,  #435 (line in Coconut source)
                -(2**62),  #436 (line in Coconut source)
                2**62,  #437 (line in Coconut source)
                -(2**62) - 1,  #438 (line in Coconut source)
                2**63 - 1,  #439 (line in Coconut source)
                -(2**63)]),  #440 (line in Coconut source)
        "0a230001020304feffffff07ffffffff0780808080088180808008feffffff0fffffffff0f"  #443 (line in Coconut source)
        + "123f0001020304feffffffffffffff7fffffffffffffffff7f8080808080808080800181808080"  #444 (line in Coconut source)
        + "808080808001feffffffffffffffff01ffffffffffffffffff01")]  #445 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #393 (line in Coconut source)


@pytest.mark.parametrize("x, encoded", _GOLDEN)  #450 (line in Coconut source)
@_coconut_lazy_annotated  #451 (line in Coconut source)
def test_golden(x, encoded) -> None:  #451 (line in Coconut source)
    """Haskell's files, and its types, from its tests."""  #452 (line in Coconut source)
    assert toLazyByteString(x) == bytes.fromhex(encoded)  #453 (line in Coconut source)
    assert fromByteString(type(x), bytes.fromhex(encoded)) == Right(x)  #454 (line in Coconut source)



class Small(_coconut.NamedTuple("Small", [("a", 'sint64'), ("b", 'str'), ("c", '_coconut.typing.Sequence[int]'), ("d", 'Maybe[bool]'), ("e", 'T.Dict[str, float]'), ("f", 'IntOf32'), ("g", 'Gap')])):  #457 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    _coconut_is_data = True  #457 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f', 'g')  #457 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #457 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #457 (line in Coconut source)
    def __eq__(self, other):  #457 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #457 (line in Coconut source)
    def __hash__(self):  #457 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #457 (line in Coconut source)
    if not TYPE_CHECKING:  #457 (line in Coconut source)
        a: sint64  #457 (line in Coconut source)
        b: str  #457 (line in Coconut source)
        c: _coconut.typing.Sequence[int]  #457 (line in Coconut source)
        d: Maybe[bool]  #457 (line in Coconut source)
        e: T.Dict[str, float]  #457 (line in Coconut source)
        f: IntOf32  #457 (line in Coconut source)
        g: Gap  #457 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #457 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #457 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #457 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #457 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #457 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f, g,) = _coconut.data_field_getters(7)  #457 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #457 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f', 'g'))  #457 (line in Coconut source)


def test_round_trips() -> None:  #468 (line in Coconut source)
    def there_and_back(x: Small) -> bool:  #469 (line in Coconut source)
        return fromByteString(Small, toLazyByteString(x)) == Right(x) and (  #470 (line in Coconut source)
            J.eitherDecode(Small, J.encode(J.jsonPBOptions, x)) == Right(x))  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(there_and_back, None, lambda: {"Small": lambda: Small, "bool": lambda: bool})  #469 (line in Coconut source)


    assert (isSuccess)(unIO(quickCheckResult(there_and_back)))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trips)  #468 (line in Coconut source)


def test_other_writers() -> None:  #477 (line in Coconut source)
    """What's allowed, although nothing here writes it."""  #478 (line in Coconut source)
    # packed or not, whatever the type says, and in several pieces:
    pieces = (  #480 (line in Coconut source)
        Encode.packedVarints(3, [1, 2])  #481 (line in Coconut source)
        + Encode.int64(3, 3)  #482 (line in Coconut source)
        + Encode.packedVarints(3, [4,]))  #483 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Nested_, pieces)).x.packed == [1, 2, 3, 4]  #485 (line in Coconut source)
    # fields that aren't known, and in another order:
    more = Encode.text(99, "?") + Encode.int32(2, 5) + Encode.text(1, "a")  #487 (line in Coconut source)
    assert fromByteString(Nested_, more) == Right(Nested_("a", 5, [], []))  #488 (line in Coconut source)
    # a message in two pieces is merged:
    twice = Encode.embedded(1, Encode.text(1, "a")) + Encode.embedded(  #490 (line in Coconut source)
        1, Encode.int32(2, 5))  #491 (line in Coconut source)
    assert fromByteString(WithNesting, twice) == Right(  #493 (line in Coconut source)
        WithNesting(Nested_("a", 5, [], [])))  #494 (line in Coconut source)
    # the last of a oneof counts:
    both = Encode.int64(26, 1) + Encode.text(24, "a@b")  #497 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Everything, both)).x.x == Email("a@b")  #498 (line in Coconut source)
    # an entry without its value:
    entry = Encode.embedded(5, Encode.text(1, "k"))  #500 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Small, entry)).x.e == {"k": 0.0}  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_writers)  #477 (line in Coconut source)


def test_enums() -> None:  #504 (line in Coconut source)
    class Open(_coconut.NamedTuple("Open", [("suit", 'Enumerated[Suit]'), ("suits", '_coconut.typing.Sequence[Enumerated[Suit]]')])):  #505 (line in Coconut source)
        __slots__ = ()  #505 (line in Coconut source)
        _coconut_is_data = True  #505 (line in Coconut source)
        __match_args__ = ('suit', 'suits')  #505 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #505 (line in Coconut source)
        def __eq__(self, other):  #505 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #505 (line in Coconut source)
        def __hash__(self):  #505 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #505 (line in Coconut source)
        if not TYPE_CHECKING:  #505 (line in Coconut source)
            suit: Enumerated[Suit]  #505 (line in Coconut source)
            suits: _coconut.typing.Sequence[Enumerated[Suit]]  #505 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #505 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #505 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #505 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #505 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #505 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #505 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (suit, suits,) = _coconut.data_field_getters(2)  #505 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #505 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Enumerated": lambda: Enumerated, "Suit": lambda: Suit, "_coconut": lambda: _coconut}, data_fields=('suit', 'suits'))  #505 (line in Coconut source)

    five = Encode.int32(1, 5) + Encode.packedVarints(2, [1, 7])  #507 (line in Coconut source)
    assert fromByteString(Open, five) == Right(Open(5, [Spades(), 7]))  #508 (line in Coconut source)
    assert toLazyByteString(Open(5, [Spades(), 7])) == five  #509 (line in Coconut source)
    closed = fromByteString(WithEnum, Encode.int32(1, 5))  #510 (line in Coconut source)
    assert "SomeEnum has nothing with the number 5" in str(T.cast(T.Any, closed).x)  #511 (line in Coconut source)
    assert enumerate_(Gap) == [("NONE", 0), ("THREE", 3)]  #512 (line in Coconut source)
    assert enumerate_(Suit) == [("Hearts", 0), ("Spades", 1), ("Clubs", 2)]  #513 (line in Coconut source)
    assert nameOf(Gap) == "gap"  #514 (line in Coconut source)
    assert toProtoEnumMay(bool, 1) == Just(True)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums)  #504 (line in Coconut source)


def test_own_instances() -> None:  #518 (line in Coconut source)
    class Hex(_coconut.NamedTuple("Hex", [("digits", 'str')])):  #519 (line in Coconut source)
        __slots__ = ()  #519 (line in Coconut source)
        _coconut_is_data = True  #519 (line in Coconut source)
        __match_args__ = ('digits',)  #519 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
        def __eq__(self, other):  #519 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #519 (line in Coconut source)
        def __hash__(self):  #519 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #519 (line in Coconut source)
        if not TYPE_CHECKING:  #519 (line in Coconut source)
            digits: str  #519 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #519 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)

        @_coconut_tco  #520 (line in Coconut source)
        def __encodeMessage__(self) -> bytes:  #520 (line in Coconut source)
            return _coconut_tail_call_of(Encode.byteString)(  #520 (line in Coconut source)
                1, bytes.fromhex(self.digits))  #521 (line in Coconut source)


        @staticmethod  #524 (line in Coconut source)
        @_coconut_tco  #525 (line in Coconut source)
        def __decodeMessage__(bs: bytes) -> Hex:  #525 (line in Coconut source)
            return _coconut_tail_call_of(Hex)(T.cast(T.Any, _decoded(Decode.one(Decode.byteString, b""), bs)).x.hex())  #526 (line in Coconut source)


        def __toJSONPB__(self, options: J.Options) -> str:  #528 (line in Coconut source)
            return self.digits  #528 (line in Coconut source)


        @staticmethod  #530 (line in Coconut source)
        @_coconut_tco  #531 (line in Coconut source)
        def __parseJSONPB__(v: str) -> Hex:  #531 (line in Coconut source)
            return _coconut_tail_call_of(Hex)(v)  #531 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"bytes": lambda: bytes, "Hex": lambda: Hex, "J": lambda: J, "str": lambda: str}, data_fields=('digits',))  #531 (line in Coconut source)

    class Holder(_coconut.NamedTuple("Holder", [("hex_", 'Hex'), ("more", '_coconut.typing.Sequence[Hex]')])):  #533 (line in Coconut source)
        __slots__ = ()  #533 (line in Coconut source)
        _coconut_is_data = True  #533 (line in Coconut source)
        __match_args__ = ('hex_', 'more')  #533 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #533 (line in Coconut source)
        def __eq__(self, other):  #533 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #533 (line in Coconut source)
        def __hash__(self):  #533 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #533 (line in Coconut source)
        if not TYPE_CHECKING:  #533 (line in Coconut source)
            hex_: Hex  #533 (line in Coconut source)
            more: _coconut.typing.Sequence[Hex]  #533 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #533 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #533 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #533 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #533 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #533 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #533 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (hex_, more,) = _coconut.data_field_getters(2)  #533 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #533 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Hex": lambda: Hex, "_coconut": lambda: _coconut}, data_fields=('hex_', 'more'))  #533 (line in Coconut source)

    x = Holder(Hex("ff00"), [Hex("01"),])  #535 (line in Coconut source)
    assert toLazyByteString(x) == b"\n\x04\n\x02\xff\0\x12\x03\n\x01\x01"  #536 (line in Coconut source)
    assert fromByteString(Holder, toLazyByteString(x)) == Right(x)  #537 (line in Coconut source)
    assert J.encode(J.jsonPBOptions, x) == b'{"hex":"ff00","more":["01"]}'  #538 (line in Coconut source)
    assert J.eitherDecode(Holder, J.encode(J.jsonPBOptions, x)) == Right(x)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_instances)  #518 (line in Coconut source)


def test_mistakes() -> None:  #542 (line in Coconut source)
    class Unwritable(_coconut.NamedTuple("Unwritable", [("x", 'complex')])):  #543 (line in Coconut source)
        __slots__ = ()  #543 (line in Coconut source)
        _coconut_is_data = True  #543 (line in Coconut source)
        __match_args__ = ('x',)  #543 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #543 (line in Coconut source)
        def __eq__(self, other):  #543 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #543 (line in Coconut source)
        def __hash__(self):  #543 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #543 (line in Coconut source)
        if not TYPE_CHECKING:  #543 (line in Coconut source)
            x: complex  #543 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #543 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #543 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #543 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #543 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #543 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #543 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #543 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"complex": lambda: complex}, data_fields=('x',))  #543 (line in Coconut source)

    assert "MessageField" in str(raised(lambda: toLazyByteString(Unwritable(1j))))  #545 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLazyByteString(Trivial(2**31))), OverflowError)  #546 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLazyByteString(def_(Everything)._replace(g=-1))), (  #547 (line in Coconut source)
        OverflowError))  #548 (line in Coconut source)
    assert fromByteString(Trivial, b"\n\0") == Left(Decode.WireTypeError(  #550 (line in Coconut source)
        "Wrong wiretype. Expected varint but got LengthDelimitedField(value=b'')"))  #551 (line in Coconut source)
    assert fromB64(Trivial, b"CHs") == Right(Trivial(123))  #553 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mistakes)  #542 (line in Coconut source)


def test_json() -> None:  #559 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, _FULL)) == json.loads(_FULL_JSON)  #560 (line in Coconut source)
    assert J.eitherDecode(Everything, _FULL_JSON) == Right(_FULL)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #559 (line in Coconut source)


class Names(_coconut.NamedTuple("Names", [("first_name", 'str'), ("lastName_", '_coconut.typing.Union[T.Annotated[str, ProtoField(name="LAST")]]'), ("pick", '_coconut.typing.Optional[Contact]')])):  #564 (line in Coconut source)
    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('first_name', 'lastName_', 'pick')  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        first_name: str  #564 (line in Coconut source)
        lastName_: T.Annotated[str, ProtoField(name="LAST")]  #564 (line in Coconut source)
        pick: _coconut.typing.Optional[Contact]  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first_name, lastName_, pick,) = _coconut.data_field_getters(3)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first_name', 'lastName_', 'pick'))  #564 (line in Coconut source)


def test_json_options() -> None:  #571 (line in Coconut source)
    x = Names("Ada", "", Email("a@b"))  #572 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, x)) == {  #573 (line in Coconut source)
        "firstName": "Ada",  #574 (line in Coconut source)
        "email": "a@b"}  #575 (line in Coconut source)
    assert json.loads(J.encode(J.defaultOptions, x)) == {  #577 (line in Coconut source)
        "firstName": "Ada", "LAST": "", "pick": {"email": "a@b"}}  #578 (line in Coconut source)
    kept = J.Options(True, False, True)  #580 (line in Coconut source)
    assert json.loads(J.encode(kept, x)) == {  #581 (line in Coconut source)
        "first_name": "Ada",  #582 (line in Coconut source)
        "LAST": "",  #583 (line in Coconut source)
        "email": "a@b"}  #584 (line in Coconut source)
    assert [  #586 (line in Coconut source)
        J.eitherDecode(Names, J.encode(options, x))  #587 (line in Coconut source)
        for options in (J.jsonPBOptions, J.defaultOptions, kept)  #588 (line in Coconut source)
        ] == [Right(x),] * 3  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_options)  #571 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def _read(tp: T.Any, v: T.Any) -> T.Any:  #592 (line in Coconut source)
    return _coconut_tail_call_of(J.eitherDecode)(tp, json.dumps(v))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #592 (line in Coconut source)


def test_json_reading() -> None:  #595 (line in Coconut source)
    base = def_(Everything)  #596 (line in Coconut source)
    accepted: T.List[(_coconut.typing.Tuple[T.Dict[str, T.Any], T.Dict[str, T.Any]])] = [(  #597 (line in Coconut source)
            {"a": "5", "b": 6, "d": "7", "l": "1e3", "k": 3},  #599 (line in Coconut source)
            dict(a=5, b=6, d=7, l=1000.0, k=3.0)),  #600 (line in Coconut source)
        ({"a": 5.0, "o": "_-8", "p": 1}, dict(a=5, o=b"\xff\xef", p=Spades())),  #602 (line in Coconut source)
        ({"l": "-Infinity", "r": None, "p": None}, dict(l=float("-inf"))), (  #603 (line in Coconut source)
            {"y": "2024-02-29T14:30:00.5+02:00", "z": "-1.5s"},  #605 (line in Coconut source)
            dict(y=moment(1709209800500000000), z=NominalDiffTime(-1500000000 * 1000)))]  #606 (line in Coconut source)
    assert [_read(Everything, given) for given, _ in accepted] == [  #609 (line in Coconut source)
        Right(base._replace(**expected)) for _, expected in accepted]  #610 (line in Coconut source)
    rejected: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #612 (line in Coconut source)
        ([], "expected an object for Everything, but got []"),  #613 (line in Coconut source)
        ({"a": 1.5}, "a: expected an integer, but got 1.5"),  #614 (line in Coconut source)
        ({"a": 2**31}, "a: 2147483648 doesn't fit into 32 bits"),  #615 (line in Coconut source)
        ({"a": True}, "a: expected a number, but got True"),  #616 (line in Coconut source)
        ({"m": 1}, "m: expected true or false, but got 1"),  #617 (line in Coconut source)
        ({"s": ["a", 1]}, "s: [1]: expected a string, but got 1"), (  #618 (line in Coconut source)
            {"w": {"kids": [{"name": 1},]}},  #620 (line in Coconut source)
            "w: kids: [0]: name: expected a string, but got 1"), (  #621 (line in Coconut source)
            {"p": "Diamonds"},  #624 (line in Coconut source)
            "p: expected one of Hearts, Spades, Clubs, but got 'Diamonds'"),  #625 (line in Coconut source)
        ({"o": "%"}, "o: expected a string in base 64, but got '%'"), (  #627 (line in Coconut source)
            {"y": "today"},  #629 (line in Coconut source)
            "y: expected a moment such as 2024-02-29T12:30:00.5Z, but got 'today'"),  #630 (line in Coconut source)
        ({"z": 1}, "z: expected a duration such as 1.5s, but got 1"),  #632 (line in Coconut source)
        ({"v": []}, "v: expected an object, but got []"),  #633 (line in Coconut source)
        ({"r": {}}, "r: expected an array, but got {}")]  #634 (line in Coconut source)
    assert [_read(Everything, given) for given, _ in rejected] == [  #636 (line in Coconut source)
        Left(problem) for _, problem in rejected]  #637 (line in Coconut source)


# .proto files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_reading)  #595 (line in Coconut source)


_PROTO = r"""syntax = "proto3";
package shop.v1;
import public "google/protobuf/any.proto";
option java_package = "com.\x41\102c" "def\n";
option optimize_for = SPEED;
message Extra {
  int32 n = 1;
}
message Outer {
  option deprecated = true;
  reserved 2, 9 to 11, 40 to 536870911;
  reserved "foo", "bar";
  message Nested {
    enum E {
      option allow_alias = true;
      A = 0;
      B = 1;
      C = 1;
      D = -5;
    }
    E e = 1 [deprecated = true, (my_opt) = "x]"];
  }
  Nested n = 1;
  .shop.v1.Outer.Nested m = 3;
  map<string, Nested.E> messages = 4;
  repeated Nested optional_thing = 5;
  optional string string = 6;
  oneof pick {
    string a = 7 [(extra) = {n: 3 s: "}"}];
    .google.protobuf.Any b = 8;
  }
  int32 message = 12 [(extra).n = 3, json_name = "said"];
  repeated int32 from = 14 [packed = false];
}
enum Neg {
  reserved 5 to 2147483647;
  Z = 0;
}
service Shop {
  option deprecated = false;
  rpc Go (stream Outer) returns (Extra);
  rpc Og (Outer) returns (stream Extra) {
    option idempotency_level = 1.5;
  }
}
"""  #689 (line in Coconut source)


def proto(s: str) -> D.DotProto:  #692 (line in Coconut source)
    _coconut_case_match_to_0 = D.parseProto(s)  #693 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #694 (line in Coconut source)
    if TYPE_CHECKING:  #694 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #694 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #694 (line in Coconut source)
        x = _coconut.unmatched  #694 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #694 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #694 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #694 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #694 (line in Coconut source)
            _coconut_case_match_check_0 = True  #694 (line in Coconut source)
    if _coconut_case_match_check_0:  #694 (line in Coconut source)
        x = _coconut_match_set_name_x  #694 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #694 (line in Coconut source)
        return x  #695 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #696 (line in Coconut source)
        if TYPE_CHECKING:  #696 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #696 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #696 (line in Coconut source)
            problem = _coconut.unmatched  #696 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #696 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #696 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #696 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #696 (line in Coconut source)
                _coconut_case_match_check_0 = True  #696 (line in Coconut source)
        if _coconut_case_match_check_0:  #696 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #696 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #696 (line in Coconut source)
            raise AssertionError(str(problem))  #697 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #693 (line in Coconut source)
        if TYPE_CHECKING:  #693 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #693 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #693 (line in Coconut source)
                _coconut.match_already_handled()  #693 (line in Coconut source)
            else:  #693 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #693 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #693 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(proto)  #692 (line in Coconut source)


def test_parsing() -> None:  #700 (line in Coconut source)
    parsed = proto(_PROTO)  #701 (line in Coconut source)
    assert D.toProtoFileDef(parsed) == _PROTO.replace(  #702 (line in Coconut source)
        r'"com.\x41\102c" "def\n"', r'"com.ABcdef\n"')  #703 (line in Coconut source)
    assert parsed.protoPackage == D.Dots(("shop", "v1"))  #705 (line in Coconut source)
    assert parsed.protoImports == (  #706 (line in Coconut source)
        D.DotProtoImport("public", "google/protobuf/any.proto"),)  #707 (line in Coconut source)
    assert parsed.protoDefinitions[0] == D.DotProtoMessage("", D.Single("Extra"), (  #709 (line in Coconut source)
        D.DotProtoMessageField(D.DotProtoField(1, D.Prim(D.Int32()), D.Single("n"))),))  #710 (line in Coconut source)
    loose = """/* a comment */ syntax = 'proto3'; // another
    ;; message /* here */ A{;int32 a=0x1;;oneof b { } } extend google.protobuf.FieldOptions {
    string my_opt = 50001; } ;"""  #714 (line in Coconut source)
    assert D.toProtoFileDef(proto(loose)) == """syntax = "proto3";
message A {
  int32 a = 1;
  oneof b {
  }
}
"""  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing)  #700 (line in Coconut source)


def test_parse_errors() -> None:  #724 (line in Coconut source)
    wrong = [  #725 (line in Coconut source)
        "message A {}",  #726 (line in Coconut source)
        'syntax = "proto2";',  #727 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a; }',  #728 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a = 1x; }',  #729 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a = 1;',  #730 (line in Coconut source)
        'syntax = "proto3"; messageA {}',  #731 (line in Coconut source)
        'syntax = "proto3"; option a = "\n";']  #732 (line in Coconut source)
    assert all(((isinstance)(D.parseProto(s), Left) for s in wrong))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_errors)  #724 (line in Coconut source)


def test_rendering_options() -> None:  #737 (line in Coconut source)
    options = D.RenderingOptions(  #738 (line in Coconut source)
        roSelectorName=lambda message_name, name, number: f"{D.identifierText(name)}_{number}",  #739 (line in Coconut source)
        roEnumMemberName=lambda enum_name, name: (  #740 (line in Coconut source)
            f"{D.identifierText(enum_name)}_{D.identifierText(name)}"))  #741 (line in Coconut source)
    defs = [message(Trivial), enum(Suit)]  #744 (line in Coconut source)
    assert D.toProtoFile(options, D.packageFromDefs("p", defs)) == """syntax = "proto3";
package p;
message Trivial {
  int32 trivialField_1 = 1;
}
enum Suit {
  Suit_Hearts = 0;
  Suit_Spades = 1;
  Suit_Clubs = 2;
}
"""  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering_options)  #737 (line in Coconut source)


@protoNamed("order", comment="What someone\nwants.")  #758 (line in Coconut source)
class Order(_coconut.NamedTuple("Order", [("itemName", '_coconut.typing.Union[T.Annotated[str, ProtoField(3, name="item_name", comment="as on the shelf")]]'), ("amounts", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[sint32], ProtoField(packed=False)]]'), ("to", '_coconut.typing.Optional[Contact]'), ("when", 'UTCTime'), ("gap", '_coconut.typing.Optional[Gap]'), ("note", 'StringValue'), ("prices", 'T.Mapping[str, float32]')])):  #759 (line in Coconut source)
    __slots__ = ()  #759 (line in Coconut source)
    _coconut_is_data = True  #759 (line in Coconut source)
    __match_args__ = ('itemName', 'amounts', 'to', 'when', 'gap', 'note', 'prices')  #759 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #759 (line in Coconut source)
    def __eq__(self, other):  #759 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #759 (line in Coconut source)
    def __hash__(self):  #759 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        itemName: T.Annotated[str, ProtoField(3, name="item_name", comment="as on the shelf")]  #759 (line in Coconut source)
        amounts: T.Annotated[_coconut.typing.Sequence[sint32], ProtoField(packed=False)]  #759 (line in Coconut source)
        to: _coconut.typing.Optional[Contact]  #759 (line in Coconut source)
        when: UTCTime  #759 (line in Coconut source)
        gap: _coconut.typing.Optional[Gap]  #759 (line in Coconut source)
        note: StringValue  #759 (line in Coconut source)
        prices: T.Mapping[str, float32]  #759 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #759 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #759 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #759 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #759 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #759 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemName, amounts, to, when, gap, note, prices,) = _coconut.data_field_getters(7)  #759 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #759 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemName', 'amounts', 'to', 'when', 'gap', 'note', 'prices'))  #759 (line in Coconut source)


def test_definitions() -> None:  #772 (line in Coconut source)
    assert D.toProtoFileDef(D.packageFromDefs("p", definitions(Order))) == """syntax = "proto3";
package p;
// What someone
// wants.
message order {
  string item_name = 3;
    // as on the shelf
  repeated sint32 amounts = 4 [packed = false];
  oneof to {
    string email = 5;
    Inner who = 6;
    int64 number = 7;
  }
  google.protobuf.Timestamp when = 8;
  optional gap gap = 9;
  google.protobuf.StringValue note = 10;
  map<string, float> prices = 11;
}
message Inner {
  string name = 1;
  sint32 level = 2;
  repeated Inner kids = 3;
}
enum gap {
  NONE = 0;
  THREE = 3;
}
"""  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definitions)  #772 (line in Coconut source)


def test_generate(monkeypatch) -> None:  #803 (line in Coconut source)
    code = compileDotProto("shop.proto", proto(_PROTO))  #804 (line in Coconut source)
    assert """
data Outer(
    n: Outer_Nested? = None,
    m: T.Annotated[Outer_Nested?, ProtoField(3)] = None,
    messages: T.Mapping[str, Enumerated[Outer_Nested_E]] = frozendict(),
    optional_thing: Outer_Nested[] = [],
    string: str? = None,
    pick: OuterPick? = None,
    message: T.Annotated[int32, ProtoField(12, jsonName='said')] = 0,
    from_: T.Annotated[int32[], ProtoField(14, name='from', packed=False)] = [],
)
""" in code, TYPE_CHECKING or _coconut_assert_msg('"""\ndata Outer(\n    n: Outer_Nested? = None,\n    m: T.Annotated[Outer_Nested?, ProtoField(3)] = None,\n    messages: T.Mapping[str, Enumerated[Outer_Nested_E]] = frozendict(),\n    optional_thing: Outer_Nested[] = [],\n    string: str? = None,\n    pick: OuterPick? = None,\n    message: T.Annotated[int32, ProtoField(12, jsonName=\'said\')] = 0,\n    from_: T.Annotated[int32[], ProtoField(14, name=\'from\', packed=False)] = [],\n)\n""" in code', 'code', code)  #816 (line in Coconut source)
    assert """
data Shop(
    Go: Outer$[] -> IO[Extra],
    Og: Outer -> IO[Extra$[]],
)
""" in code, TYPE_CHECKING or _coconut_assert_msg('"""\ndata Shop(\n    Go: Outer$[] -> IO[Extra],\n    Og: Outer -> IO[Extra$[]],\n)\n""" in code', 'code', code)  #822 (line in Coconut source)
    made = compiled(monkeypatch, code)  #823 (line in Coconut source)
    Outer = made["Outer"]  #824 (line in Coconut source)
    assert enumerate_(made["Outer_Nested_E"]) == [  #825 (line in Coconut source)
        ("A", 0),  #826 (line in Coconut source)
        ("B", 1),  #827 (line in Coconut source)
        ("C", 1),  #828 (line in Coconut source)
        ("D", -5)]  #829 (line in Coconut source)
    go = made["Shop_Go"]  #831 (line in Coconut source)
    assert (go.rpcServiceName, go.rpcMethodName) == ("shop.v1.Shop", "Go")  #832 (line in Coconut source)
    assert go.rpcStreamingType == Just(ClientStreaming())  #833 (line in Coconut source)
    assert made["Shop_Og"].rpcStreamingType == Just(ServerStreaming())  #834 (line in Coconut source)
    assert go.rpcDeserializeOutput(go.rpcSerializeOutput(made["Extra"](5))) == Right(  #835 (line in Coconut source)
        made["Extra"](5))  #836 (line in Coconut source)
    x = Outer(  #838 (line in Coconut source)
        m=made["Outer_Nested"](made["Outer_Nested_ED"]()),  #839 (line in Coconut source)
        messages={"k": made["Outer_Nested_EB"](), "l": 9},  #840 (line in Coconut source)
        pick=made["OuterPickB"](Any("t", b"v")),  #841 (line in Coconut source)
        message=3,  #842 (line in Coconut source)
        from_=[1, 2])  #843 (line in Coconut source)
    assert fromByteString(Outer, toLazyByteString(x)) == Right(x)  #845 (line in Coconut source)
    assert Outer() == def_(Outer)  #846 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, x))["said"] == 3  #847 (line in Coconut source)
    # (the types say what the file did, apart from names that were nested)
    assert "  oneof pick {\n    string a = 7;\n    Any b = 8;\n  }\n" in D.toProtoFileDef(  #849 (line in Coconut source)
        D.packageFromDefs("p", definitions(Outer)))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate)  #803 (line in Coconut source)


def test_generate_files(monkeypatch, tmp_path) -> None:  #854 (line in Coconut source)
    (tmp_path / "in" / "a_b").mkdir(parents=True)  #855 (line in Coconut source)
    write = lambda path, text: (tmp_path / "in" / path).write_text(  #856 (line in Coconut source)
        'syntax = "proto3";' + text)  #857 (line in Coconut source)
    write("a_b/far.proto", "package a.far; message Far { int32 x = 1; }")  #859 (line in Coconut source)
    write(  #860 (line in Coconut source)
        "near.proto", 'package a; import public "a_b/far.proto"; enum List { NONE = 0; }')  #861 (line in Coconut source)
    write("main.proto", """package a.b;
        import "near.proto"; import "google/protobuf/timestamp.proto";
        message Main { far.Far far = 1; repeated List lists = 2; optional int64 n = 3;
            google.protobuf.Timestamp at = 4; google.protobuf.BoolValue sure = 5; }""")  #866 (line in Coconut source)
    out = tmp_path / "out"  #867 (line in Coconut source)
    args = lambda path: CompileArgs([str(tmp_path / "in"),], path, str(out), "gen.")  #868 (line in Coconut source)
    assert [  #869 (line in Coconut source)
        unIO(compileDotProtoFile(args(path)))  #870 (line in Coconut source)
        for path in ("a_b/far.proto", "near.proto", "main.proto")  #871 (line in Coconut source)
        ] == [Right(()),] * 3  #872 (line in Coconut source)
    main = (out / "Main.coco").read_text(encoding="utf-8")  #873 (line in Coconut source)
    assert main == '''"""Types from main.proto."""

from gen.AB.Far import Far
from gen.Near import List
from prelude.Data.Time.Clock import UTCTime
from prelude.Proto3.Suite.Types import BoolValue, Enumerated


data Main(
    far: Far? = None,
    lists: Enumerated[List][] = [],
    n: int? = None,
    at: UTCTime? = None,
    sure: BoolValue = None,
)
''', TYPE_CHECKING or _coconut_assert_msg('main == \'\'\'"""Types from main.proto."""\n\nfrom gen.AB.Far import Far\nfrom gen.Near import List\nfrom prelude.Data.Time.Clock import UTCTime\nfrom prelude.Proto3.Suite.Types import BoolValue, Enumerated\n\n\ndata Main(\n    far: Far? = None,\n    lists: Enumerated[List][] = [],\n    n: int? = None,\n    at: UTCTime? = None,\n    sure: BoolValue = None,\n)\n\'\'\'', 'main', main)  #889 (line in Coconut source)
    consume(  #890 (line in Coconut source)
        (compiled(monkeypatch, (out / path).read_text(encoding="utf-8"), name)  #891 (line in Coconut source)
        for path, name in (("AB/Far.coco", "gen.AB.Far"), ("Near.coco", "gen.Near"))))  #892 (line in Coconut source)
    Main = compiled(monkeypatch, main)["Main"]  #894 (line in Coconut source)
    x = Main(n=3, at=moment(5), sure=False)  #895 (line in Coconut source)
    assert fromByteString(Main, toLazyByteString(x)) == Right(x)  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate_files)  #854 (line in Coconut source)


def test_generate_errors(tmp_path) -> None:  #899 (line in Coconut source)
    go = lambda text: raised(lambda: compileDotProto("x", proto('syntax = "proto3"; ' + text)))  #900 (line in Coconut source)
    assert str(go("message A { B b = 1; }")) == "there's no B in A"  #901 (line in Coconut source)
    assert "first value" in str(go("enum A { B = 1; }"))  #902 (line in Coconut source)
    args = CompileArgs([str(tmp_path),], "none.proto", str(tmp_path))  #903 (line in Coconut source)
    assert "can't find none.proto" in str(  #904 (line in Coconut source)
        T.cast(T.Any, unIO(compileDotProtoFile(args))).x)  #905 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(compileDotProtoFileOrDie(args))), CompileError)  #907 (line in Coconut source)
    assert moduleName("foo/bar_baz.proto") == "Foo.BarBaz"  #908 (line in Coconut source)
    assert typeLikeName("fooBar") == "FooBar"  #909 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate_errors)  #899 (line in Coconut source)
