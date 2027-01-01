#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3b7d249

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_proto3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Protocol Buffers (Proto3.Wire and Proto3.Suite)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.Proto3.Suite.DotProto.Generate import CompileArgs  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import CompileError  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProto  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProtoFile  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import compileDotProtoFileOrDie  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import moduleName  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Generate import typeLikeName  #14 (line in Coconut source)
import prelude.Proto3.Suite.JSONPB as J  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Proto3.Suite")  # NOQA (all of it is tested)  #24 (line in Coconut source)
from prelude.Proto3.Suite import *  # NOQA (all of it is tested)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #24 (line in Coconut source)
from prelude.Proto3.Wire.Class import toProtoEnumMay  #25 (line in Coconut source)
import prelude.Proto3.Wire.Decode as Decode  #26 (line in Coconut source)
import prelude.Proto3.Wire.Encode as Encode  #27 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #28 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #28 (line in Coconut source)
from prelude.tests.helpers import compiled  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


# Proto3.Wire:


_ENCODED: T.List[(_coconut.typing.Tuple[str, bytes, bytes])] = [  #35 (line in Coconut source)
    # (from the documentation of Haskell's)
    ("int32", Encode.int32(1, 42), b"\b*"),  #37 (line in Coconut source)
    ("int64", Encode.int64(1, -42), b"\b\xd6\xff\xff\xff\xff\xff\xff\xff\xff\x01"),  #38 (line in Coconut source)
    ("uint32", Encode.uint32(1, 42), b"\b*"),  #39 (line in Coconut source)
    ("sint32", Encode.sint32(1, -42), b"\bS"),  #40 (line in Coconut source)
    ("sint32 max", Encode.sint32(1, 2**31 - 1), b"\b\xfe\xff\xff\xff\x0f"),  #41 (line in Coconut source)
    ("sint32 min", Encode.sint32(1, -(2**31)), b"\b\xff\xff\xff\xff\x0f"),  #42 (line in Coconut source)
    ("sint64 min", Encode.sint64(1, -(2**63)), b"\b" + b"\xff" * 9 + b"\x01"),  #43 (line in Coconut source)
    ("fixed32", Encode.fixed32(1, 42), b"\r*\0\0\0"),  #44 (line in Coconut source)
    ("fixed64", Encode.fixed64(1, 42), b"\t*\0\0\0\0\0\0\0"),  #45 (line in Coconut source)
    ("sfixed32", Encode.sfixed32(1, -2), b"\r\xfe\xff\xff\xff"),  #46 (line in Coconut source)
    ("sfixed64", Encode.sfixed64(1, -42), b"\t\xd6\xff\xff\xff\xff\xff\xff\xff"),  #47 (line in Coconut source)
    ("float", Encode.float(1, 3.14), b"\r\xc3\xf5H@"),  #48 (line in Coconut source)
    ("double", Encode.double(1, 3.14), b"\t\x1f\x85\xebQ\xb8\x1e\t@"),  #49 (line in Coconut source)
    ("bool", Encode.bool(1, True), b"\b\x01"),  #50 (line in Coconut source)
    ("text", Encode.text(1, "testing"), b"\n\atesting"),  #51 (line in Coconut source)
    ("nothing", Encode.bytesIfNonempty(1, b""), b""),  #52 (line in Coconut source)
    ("embedded", Encode.embedded(1, b""), b"\n\0"),  #53 (line in Coconut source)
    ("nothing embedded", Encode.embeddedIfNonempty(1, b""), b""), (  #54 (line in Coconut source)
        "two embedded",  #56 (line in Coconut source)
        Encode.embedded(  #57 (line in Coconut source)
            1, Encode.text(1, "this message") + Encode.text(2, " is embedded")),  #58 (line in Coconut source)
        b"\n\x1c\n\fthis message\x12\f is embedded"), (  #60 (line in Coconut source)
        "two in a list",  #63 (line in Coconut source)
        Encode.repeatedMessageBuilder([Encode.bool(1, True), Encode.int32(2, 42)]),  #64 (line in Coconut source)
        b"\b\x01\x10*"),  #65 (line in Coconut source)
    ("packed", Encode.packedVarints(1, [42, -42]), b"\n\v*\xd6" + b"\xff" * 8 + b"\x01"), (  #67 (line in Coconut source)
        "packed zigzags",  #69 (line in Coconut source)
        Encode.packedZigZags(1, [-42, 2**31 - 1, -(2**31)]),  #70 (line in Coconut source)
        b"\n\vS\xfe\xff\xff\xff\x0f\xff\xff\xff\xff\x0f"),  #71 (line in Coconut source)
    ("packed bools", Encode.packedBools(1, [True, False]), b"\n\x02\x01\0"),  #73 (line in Coconut source)
    ("packed fixed32", Encode.packedFixed32(1, [1, 2]), b"\n\b\x01\0\0\0\x02\0\0\0"),  #74 (line in Coconut source)
    ("packed fixed64", Encode.packedFixed64(1, [1,]), b"\n\b\x01\0\0\0\0\0\0\0"),  #75 (line in Coconut source)
    ("packed sfixed32", Encode.packedSFixed32(1, [-2,]), b"\n\x04\xfe\xff\xff\xff"),  #76 (line in Coconut source)
    ("packed sfixed64", Encode.packedSFixed64(1, [-2,]), b"\n\b\xfe" + b"\xff" * 7),  #77 (line in Coconut source)
    ("packed floats", Encode.packedFloats(1, [1, 2]), b"\n\b\0\0\x80?\0\0\0@"),  #78 (line in Coconut source)
    ("packed doubles", Encode.packedDoubles(1, [2,]), b"\n\b\0\0\0\0\0\0\0@")]  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


@pytest.mark.parametrize("name, got, expected", _ENCODED)  #83 (line in Coconut source)
@_coconut_lazy_annotated  #84 (line in Coconut source)
def test_encode(name, got, expected) -> None:  #84 (line in Coconut source)
    assert got == expected, TYPE_CHECKING or _coconut_assert_msg('got == expected', 'got', got, 'expected', expected)  #85 (line in Coconut source)



def test_encode_checks_ranges() -> None:  #88 (line in Coconut source)
    thunks: T.List[_coconut.typing.Callable[[], T.Any]] = [  #89 (line in Coconut source)
        lambda: Encode.int32(1, 2**31),  #90 (line in Coconut source)
        lambda: Encode.uint32(1, -1),  #91 (line in Coconut source)
        lambda: Encode.fixed64(1, 2**64),  #92 (line in Coconut source)
        lambda: Encode.sint64(1, 2**63)]  #93 (line in Coconut source)
    assert [type(raised(thunk)) for thunk in thunks] == [OverflowError,] * 4  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encode_checks_ranges)  #88 (line in Coconut source)


class EchoResponse(_coconut.NamedTuple("EchoResponse", [("message", 'str'), ("id", 'int')])):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('message', 'id')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        message: str  #98 (line in Coconut source)
        id: int  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, id,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'id'))  #98 (line in Coconut source)


def test_decode() -> None:  #101 (line in Coconut source)
    parser = liftA2(  #102 (line in Coconut source)
        EchoResponse,  #103 (line in Coconut source)
        (Decode.at)(Decode.one(Decode.text, ""), 1),  #104 (line in Coconut source)
        (Decode.at)(Decode.one(Decode.uint64, 0), 2))  #105 (line in Coconut source)
    echoed = Encode.text(1, "hi") + Encode.uint64(2, 7)  #107 (line in Coconut source)
    assert Decode.parse(parser, echoed) == Right(EchoResponse("hi", 7))  #108 (line in Coconut source)
    assert Decode.parse(parser, b"") == Right(EchoResponse("", 0))  #109 (line in Coconut source)
    # the last one counts:
    assert Decode.parse(parser, echoed + Encode.uint64(2, 8)) == Right(  #111 (line in Coconut source)
        EchoResponse("hi", 8))  #112 (line in Coconut source)
    assert Decode.decodeWire(echoed) == Right([  #114 (line in Coconut source)
        (1, Decode.LengthDelimitedField(b"hi")), (2, Decode.VarintField(7))])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode)  #101 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _decoded(parser: T.Any, bs: bytes) -> T.Any:  #119 (line in Coconut source)
    return _coconut_tail_call_of(Decode.parse)((Decode.at)(parser, 1), bs)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #119 (line in Coconut source)


def test_decode_fields() -> None:  #122 (line in Coconut source)
    many = Encode.int32(1, 1) + Encode.int32(1, -2)  #123 (line in Coconut source)
    assert _decoded(Decode.repeated(Decode.int32), many) == Right([1, -2])  #124 (line in Coconut source)
    assert _decoded(Decode.optional(Decode.int32), many) == Right(Just(-2))  #125 (line in Coconut source)
    assert _decoded(Decode.optional(Decode.int32), b"") == Right(nothing)  #126 (line in Coconut source)
    packed = Encode.packedVarints(1, [3, 270])  #127 (line in Coconut source)
    assert _decoded(Decode.one(Decode.packedVarints, []), packed) == Right([3, 270])  #128 (line in Coconut source)
    floats = Encode.packedFloats(1, [0.5,])  #129 (line in Coconut source)
    assert _decoded(Decode.one(Decode.packedFloats, []), floats) == Right([0.5,])  #130 (line in Coconut source)
    inner = (Decode.at)(Decode.one(Decode.int32, 0), 1)  #131 (line in Coconut source)
    twice = Encode.embedded(1, Encode.int32(1, 3)) + Encode.embedded(  #132 (line in Coconut source)
        1, Encode.int32(2, 5))  #133 (line in Coconut source)
    assert _decoded(Decode.embedded(inner), twice) == Right(Just(3))  #135 (line in Coconut source)
    assert _decoded(Decode.repeated(Decode.embedded_(inner)), twice) == Right([3, 0])  #136 (line in Coconut source)
    options = Decode.oneof(nothing, [  #137 (line in Coconut source)
        (1, Decode.optional(Decode.text)), (2, Decode.optional(Decode.text))])  #138 (line in Coconut source)
    assert Decode.parse(options, Encode.text(2, "b")) == Right(Just("b"))  #140 (line in Coconut source)
    assert Decode.parse(options, b"") == Right(nothing)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode_fields)  #122 (line in Coconut source)


def test_decode_errors() -> None:  #144 (line in Coconut source)
    wrong = _decoded(Decode.one(Decode.text, ""), Encode.int32(1, 3))  #145 (line in Coconut source)
    assert wrong == Left(Decode.WireTypeError(  #146 (line in Coconut source)
        "Wrong wiretype. Expected bytes but got VarintField(value=3)"))  #147 (line in Coconut source)
    bad = [b"\b", b"\n\x05ab", b"\r\0", b"\b" + b"\xff" * 10 + b"\x01", b"\x0b", b"\0\0"]  #149 (line in Coconut source)
    assert [  #150 (line in Coconut source)
        type(  #151 (line in Coconut source)
            T.cast(T.Any, Decode.parse((Decode.at)(Decode.one(Decode.int32, 0), 9), bs)).x)  #152 (line in Coconut source)
        for bs in bad  #154 (line in Coconut source)
        ] == [Decode.BinaryError,] * len(bad)  #155 (line in Coconut source)
    inside = _decoded(  #156 (line in Coconut source)
        Decode.embedded((Decode.at)(Decode.one(Decode.text, ""), 1)),  #157 (line in Coconut source)
        Encode.embedded(1, Encode.int32(1, 3)))  #158 (line in Coconut source)
    assert "embedded message: Wrong wiretype" in str(T.cast(T.Any, inside).x)  #160 (line in Coconut source)
    assert "UTF-8" in str(T.cast(T.Any, _decoded(  #161 (line in Coconut source)
        Decode.one(Decode.text, ""), Encode.byteString(1, b"\xff")  #162 (line in Coconut source)
        )).x)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decode_errors)  #144 (line in Coconut source)


def test_fold_fields() -> None:  #166 (line in Coconut source)
    total = Decode.foldFields(  #167 (line in Coconut source)
        _coconut_frozendict({1: (Decode.int32, lambda n, acc: n + acc)}),  #168 (line in Coconut source)
        0, [  #169 (line in Coconut source)
            (1, Decode.VarintField(2)),  #171 (line in Coconut source)
            (5, Decode.VarintField(9)),  #172 (line in Coconut source)
            (1, Decode.VarintField(3))])  #173 (line in Coconut source)
    assert total == Right(5)  #176 (line in Coconut source)


# Messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold_fields)  #166 (line in Coconut source)


class _coconut_union_Suit(_coconut.union_base):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Hearts], _coconut.typing.Type[Spades], _coconut.typing.Type[Clubs]], ...]]'  #182 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Suit]]'  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_union_variants = ('Hearts', 'Spades', 'Clubs')  #182 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Suit = _coconut.class_named(_coconut_py_str('Suit'))(_coconut_union_Suit)  #182 (line in Coconut source)
class Hearts(_coconut_union_Suit, _coconut.collections.namedtuple("Hearts", ()), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ()  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

class Spades(_coconut_union_Suit, _coconut.collections.namedtuple("Spades", ()), _coconut.union_variant):  #184 (line in Coconut source)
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

class Clubs(_coconut_union_Suit, _coconut.collections.namedtuple("Clubs", ()), _coconut.union_variant):  #185 (line in Coconut source)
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



if TYPE_CHECKING:  #182 (line in Coconut source)
    Suit: _coconut.typing.TypeAlias = Hearts | Spades | Clubs  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _coconut_union_Suit.__union_variants__ = (Hearts, Spades, Clubs)  #182 (line in Coconut source)
    _coconut_union_Suit.__union__ = _coconut_union_Suit  #182 (line in Coconut source)
    Suit = _coconut_union_Suit  #182 (line in Coconut source)

@protoNamed("gap", symbols=["NONE", "THREE"], values=[0, 3])  #188 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Gap'))  #189 (line in Coconut source)
class _coconut_union_Gap(_coconut.union_base):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Gap0], _coconut.typing.Type[Gap3]], ...]]'  #189 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Gap]]'  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        _coconut_union_variants = ('Gap0', 'Gap3')  #189 (line in Coconut source)
class Gap0(_coconut_union_Gap, _coconut.collections.namedtuple("Gap0", ()), _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ()  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

class Gap3(_coconut_union_Gap, _coconut.collections.namedtuple("Gap3", ()), _coconut.union_variant):  #191 (line in Coconut source)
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



if TYPE_CHECKING:  #189 (line in Coconut source)
    Gap: _coconut.typing.TypeAlias = Gap0 | Gap3  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    _coconut_union_Gap.__union_variants__ = (Gap0, Gap3)  #189 (line in Coconut source)
    _coconut_union_Gap.__union__ = _coconut_union_Gap  #189 (line in Coconut source)
    Gap = _coconut_union_Gap  #189 (line in Coconut source)

class Inner(_coconut.NamedTuple("Inner", [("name", 'str'), ("level", 'sint32'), ("kids", '_coconut.typing.Sequence[Inner]')])):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('name', 'level', 'kids')  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        name: str  #194 (line in Coconut source)
        level: sint32  #194 (line in Coconut source)
        kids: _coconut.typing.Sequence[Inner]  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, level, kids,) = _coconut.data_field_getters(3)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'level', 'kids'))  #194 (line in Coconut source)


class _coconut_union_Contact(_coconut.union_base):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Email], _coconut.typing.Type[Who], _coconut.typing.Type[Number]], ...]]'  #197 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Contact]]'  #197 (line in Coconut source)
    else:  #197 (line in Coconut source)
        _coconut_union_variants = ('Email', 'Who', 'Number')  #197 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Contact = _coconut.class_named(_coconut_py_str('Contact'))(_coconut_union_Contact)  #197 (line in Coconut source)
class Email(_coconut_union_Contact, _coconut.NamedTuple("Email", [("email", 'str')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('email',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        email: str  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (email,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('email',))  #198 (line in Coconut source)
class Who(_coconut_union_Contact, _coconut.NamedTuple("Who", [("who", 'Inner')]), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('who',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        who: Inner  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (who,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('who',))  #199 (line in Coconut source)
class Number(_coconut_union_Contact, _coconut.NamedTuple("Number", [("number", 'int')]), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('number',)  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        number: int  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #200 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    Contact: _coconut.typing.TypeAlias = Email | Who | Number  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    _coconut_union_Contact.__union_variants__ = (Email, Who, Number)  #197 (line in Coconut source)
    _coconut_union_Contact.__union__ = _coconut_union_Contact  #197 (line in Coconut source)
    Contact = _coconut_union_Contact  #197 (line in Coconut source)

class Everything(_coconut.NamedTuple("Everything", [("a", 'int32'), ("b", 'int'), ("c", 'uint32'), ("d", 'uint64'), ("e", 'sint32'), ("f", 'sint64'), ("g", 'fixed32'), ("h", 'fixed64'), ("i", 'sfixed32'), ("j", 'sfixed64'), ("k", 'float32'), ("l", 'float'), ("m", 'bool'), ("n", 'str'), ("o", 'bytes'), ("p", 'Suit'), ("q", '_coconut.typing.Optional[int32]'), ("r", '_coconut.typing.Sequence[sint64]'), ("s", '_coconut.typing.Sequence[str]'), ("t", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]]'), ("u", '_coconut.typing.Sequence[Suit]'), ("v", 'T.Mapping[str, Inner]'), ("w", '_coconut.typing.Optional[Inner]'), ("x", '_coconut.typing.Optional[Contact]'), ("y", '_coconut.typing.Optional[UTCTime]'), ("z", '_coconut.typing.Optional[NominalDiffTime]'), ("aa", 'StringValue'), ("bb", 'Int32Value'), ("cc", '_coconut.typing.Sequence[float32]'), ("dd", 'T.Mapping[int32, Suit]')])):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'aa', 'bb', 'cc', 'dd')  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        a: int32  #203 (line in Coconut source)
        b: int  #203 (line in Coconut source)
        c: uint32  #203 (line in Coconut source)
        d: uint64  #203 (line in Coconut source)
        e: sint32  #203 (line in Coconut source)
        f: sint64  #203 (line in Coconut source)
        g: fixed32  #203 (line in Coconut source)
        h: fixed64  #203 (line in Coconut source)
        i: sfixed32  #203 (line in Coconut source)
        j: sfixed64  #203 (line in Coconut source)
        k: float32  #203 (line in Coconut source)
        l: float  #203 (line in Coconut source)
        m: bool  #203 (line in Coconut source)
        n: str  #203 (line in Coconut source)
        o: bytes  #203 (line in Coconut source)
        p: Suit  #203 (line in Coconut source)
        q: _coconut.typing.Optional[int32]  #203 (line in Coconut source)
        r: _coconut.typing.Sequence[sint64]  #203 (line in Coconut source)
        s: _coconut.typing.Sequence[str]  #203 (line in Coconut source)
        t: T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]  #203 (line in Coconut source)
        u: _coconut.typing.Sequence[Suit]  #203 (line in Coconut source)
        v: T.Mapping[str, Inner]  #203 (line in Coconut source)
        w: _coconut.typing.Optional[Inner]  #203 (line in Coconut source)
        x: _coconut.typing.Optional[Contact]  #203 (line in Coconut source)
        y: _coconut.typing.Optional[UTCTime]  #203 (line in Coconut source)
        z: _coconut.typing.Optional[NominalDiffTime]  #203 (line in Coconut source)
        aa: StringValue  #203 (line in Coconut source)
        bb: Int32Value  #203 (line in Coconut source)
        cc: _coconut.typing.Sequence[float32]  #203 (line in Coconut source)
        dd: T.Mapping[int32, Suit]  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, t, u, v, w, x, y, z, aa, bb, cc, dd,) = _coconut.data_field_getters(30)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'aa', 'bb', 'cc', 'dd'))  #203 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def moment(nanos: int) -> UTCTime:  #237 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(NominalDiffTime(nanos * 1000))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moment)  #237 (line in Coconut source)


_FULL = Everything(  #240 (line in Coconut source)
    -1,  #241 (line in Coconut source)
    2**40,  #242 (line in Coconut source)
    3,  #243 (line in Coconut source)
    2**64 - 1,  #244 (line in Coconut source)
    -5,  #245 (line in Coconut source)
    -6,  #246 (line in Coconut source)
    7,  #247 (line in Coconut source)
    8,  #248 (line in Coconut source)
    -9,  #249 (line in Coconut source)
    -10,  #250 (line in Coconut source)
    0.1,  #251 (line in Coconut source)
    12.5,  #252 (line in Coconut source)
    True,  #253 (line in Coconut source)
    "né",  #254 (line in Coconut source)
    b"\xff\0",  #255 (line in Coconut source)
    Spades(),  #256 (line in Coconut source)
    0, [-1, 1], ["", "a"], [1, -1], [Clubs(), Hearts()], {"k": Inner("", 0, [])},  #257 (line in Coconut source)
    Inner("w", -3, [Inner("x", 0, []),]), Who(Inner("me", 1, [])),  #258 (line in Coconut source)
    moment(1709209800500000000), NominalDiffTime(-1500000000 * 1000), "", 5, [1.5, -0.0],  #259 (line in Coconut source)
    {0: Spades()})  #260 (line in Coconut source)
# (made by Google's implementation, of the same message)
_FULL_BYTES = bytes.fromhex(  #263 (line in Coconut source)
    "08ffffffffffffffffff0110808080808020180320ffffffffffffffffff012809300b3d07000000"  #264 (line in Coconut source)
    + "4108000000000000004df7ffffff51f6ffffffffffffff5dcdcccc3d610000000000002940680172"  #265 (line in Coconut source)
    + "036ec3a97a02ff0080010188010092010201029a01009a010161a00101a001ffffffffffffffffff"  #266 (line in Coconut source)
    + "01aa01020200b201050a016b1200ba010a0a017710051a030a0178ca01060a026d651002da010c08"  #267 (line in Coconut source)
    + "c8f181af061080cab5ee01e2011608ffffffffffffffffff011080b6ca91feffffffff01ea0100f2"  #268 (line in Coconut source)
    + "01020805fa01080000c03f0000008082020408001001")  #269 (line in Coconut source)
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
}"""  #332 (line in Coconut source)


def test_everything() -> None:  #335 (line in Coconut source)
    assert toLazyByteString(_FULL) == _FULL_BYTES  #336 (line in Coconut source)
    back = T.cast(Everything, T.cast(T.Any, fromByteString(Everything, _FULL_BYTES)).x)  #337 (line in Coconut source)
    assert back.k != 0.1 and abs(back.k - 0.1) < 1e-7  #338 (line in Coconut source)
    assert back._replace(k=0.1) == _FULL  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_everything)  #335 (line in Coconut source)


def test_defaults() -> None:  #342 (line in Coconut source)
    zero = def_(Everything)  #343 (line in Coconut source)
    assert toLazyByteString(zero) == b""  #344 (line in Coconut source)
    assert fromByteString(Everything, b"") == Right(zero)  #345 (line in Coconut source)
    assert (zero.a, zero.n, zero.p, zero.q, zero.r, zero.v) == (  #346 (line in Coconut source)
        0,  #347 (line in Coconut source)
        "",  #348 (line in Coconut source)
        Hearts(),  #349 (line in Coconut source)
        None, [], {})  #350 (line in Coconut source)
    assert zero.x is None and zero.aa is None  #354 (line in Coconut source)
    assert [isDefault(x) for x in (0, 1, "", -0.0, False, b"a")] == [  #355 (line in Coconut source)
        True, False, True, False, True, False]  #356 (line in Coconut source)
    # what was sent although it's a default is still there, if it's optional:
    sent = zero._replace(q=0, w=Inner("", 0, []), x=Number(0))  #359 (line in Coconut source)
    assert fromByteString(Everything, toLazyByteString(sent)) == Right(sent)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults)  #342 (line in Coconut source)


class Trivial(_coconut.NamedTuple("Trivial", [("trivialField", 'int32')])):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('trivialField',)  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        trivialField: int32  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trivialField,) = _coconut.data_field_getters(1)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trivialField',))  #363 (line in Coconut source)
class MultipleFields(_coconut.NamedTuple("MultipleFields", [("a", 'float'), ("b", 'float32'), ("c", 'int32'), ("d", 'int'), ("e", 'str'), ("f", 'bool')])):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f')  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        a: float  #364 (line in Coconut source)
        b: float32  #364 (line in Coconut source)
        c: int32  #364 (line in Coconut source)
        d: int  #364 (line in Coconut source)
        e: str  #364 (line in Coconut source)
        f: bool  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f,) = _coconut.data_field_getters(6)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f'))  #364 (line in Coconut source)
class SignedInts(_coconut.NamedTuple("SignedInts", [("a", 'sint32'), ("b", 'sint64')])):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('a', 'b')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        a: sint32  #365 (line in Coconut source)
        b: sint64  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #365 (line in Coconut source)


class Nested_(_coconut.NamedTuple("Nested_", [("name", 'str'), ("n", 'int32'), ("packed", '_coconut.typing.Sequence[int32]'), ("unpacked", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]]')])):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('name', 'n', 'packed', 'unpacked')  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        name: str  #368 (line in Coconut source)
        n: int32  #368 (line in Coconut source)
        packed: _coconut.typing.Sequence[int32]  #368 (line in Coconut source)
        unpacked: T.Annotated[_coconut.typing.Sequence[int32], ProtoField(packed=False)]  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, n, packed, unpacked,) = _coconut.data_field_getters(4)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'n', 'packed', 'unpacked'))  #368 (line in Coconut source)


class WithNesting(_coconut.NamedTuple("WithNesting", [("nested", '_coconut.typing.Optional[Nested_]')])):  #376 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('nested',)  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        nested: _coconut.typing.Optional[Nested_]  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nested,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nested',))  #376 (line in Coconut source)
class WithNestingRepeated(_coconut.NamedTuple("WithNestingRepeated", [("nested", '_coconut.typing.Sequence[Nested_]')])):  #377 (line in Coconut source)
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
        nested: _coconut.typing.Sequence[Nested_]  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nested,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nested',))  #377 (line in Coconut source)


class _coconut_union_SomeEnum(_coconut.union_base):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ENUM1], _coconut.typing.Type[ENUM2], _coconut.typing.Type[ENUM3]], ...]]'  #380 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SomeEnum]]'  #380 (line in Coconut source)
    else:  #380 (line in Coconut source)
        _coconut_union_variants = ('ENUM1', 'ENUM2', 'ENUM3')  #380 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SomeEnum = _coconut.class_named(_coconut_py_str('SomeEnum'))(_coconut_union_SomeEnum)  #380 (line in Coconut source)
class ENUM1(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM1", ()), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ()  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)

class ENUM2(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM2", ()), _coconut.union_variant):  #382 (line in Coconut source)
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

class ENUM3(_coconut_union_SomeEnum, _coconut.collections.namedtuple("ENUM3", ()), _coconut.union_variant):  #383 (line in Coconut source)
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



if TYPE_CHECKING:  #380 (line in Coconut source)
    SomeEnum: _coconut.typing.TypeAlias = ENUM1 | ENUM2 | ENUM3  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    _coconut_union_SomeEnum.__union_variants__ = (ENUM1, ENUM2, ENUM3)  #380 (line in Coconut source)
    _coconut_union_SomeEnum.__union__ = _coconut_union_SomeEnum  #380 (line in Coconut source)
    SomeEnum = _coconut_union_SomeEnum  #380 (line in Coconut source)

class WithEnum(_coconut.NamedTuple("WithEnum", [("enum_", 'SomeEnum')])):  #386 (line in Coconut source)
    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ('enum_',)  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        enum_: SomeEnum  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enum_,) = _coconut.data_field_getters(1)  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enum_',))  #386 (line in Coconut source)
class WithRepetition(_coconut.NamedTuple("WithRepetition", [("xs", '_coconut.typing.Sequence[int32]')])):  #387 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('xs',)  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        xs: _coconut.typing.Sequence[int32]  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xs,) = _coconut.data_field_getters(1)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xs',))  #387 (line in Coconut source)
class WithRepeatedSigned(_coconut.NamedTuple("WithRepeatedSigned", [("a", '_coconut.typing.Sequence[sint32]'), ("b", '_coconut.typing.Sequence[sint64]')])):  #388 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ('a', 'b')  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        a: _coconut.typing.Sequence[sint32]  #388 (line in Coconut source)
        b: _coconut.typing.Sequence[sint64]  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #388 (line in Coconut source)
class WithBytes(_coconut.NamedTuple("WithBytes", [("a", 'bytes'), ("b", '_coconut.typing.Sequence[bytes]')])):  #389 (line in Coconut source)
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
        a: bytes  #389 (line in Coconut source)
        b: _coconut.typing.Sequence[bytes]  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #389 (line in Coconut source)


_GOLDEN: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #392 (line in Coconut source)
    (Trivial(123), "087b"),  #393 (line in Coconut source)
    (Trivial(-1), "08ffffffffffffffffff01"), (  #394 (line in Coconut source)
        MultipleFields(1.23, -0.5, 123, 1234567890, "Hello, world!", True),  #396 (line in Coconut source)
        "09ae47e17a14aef33f15000000bf187b20d285d8cc042a0d48656c6c6f2c20776f726c64213001"),  #397 (line in Coconut source)
    (SignedInts(-42, -84), "085310a701"),  #399 (line in Coconut source)
    (WithNesting(Nested_("123abc", 123456, [], [])), "0a0c0a0631323361626310c0c407"),  #400 (line in Coconut source)
    (WithEnum(ENUM1()), ""),  #401 (line in Coconut source)
    (WithEnum(ENUM2()), "0801"),  #402 (line in Coconut source)
    (WithRepetition([1, 2, 3, 4, 5]), "0a050102030405"),  #403 (line in Coconut source)
    (WithBytes(b"abc", [b"abc", b"123"]), "0a0361626312036162631203313233"), (  #404 (line in Coconut source)
        WithNestingRepeated([  #406 (line in Coconut source)
            Nested_("123abc", 123456, [1, 2, 3, 4], [5, 6, 7, 8]),  #407 (line in Coconut source)
            Nested_("abc123", 654321, [0, 9, 8, 7], [6, 5, 4, 3])]),  #408 (line in Coconut source)
        "0a1a0a0631323361626310c0c4071a04010203042005200620072008"  #410 (line in Coconut source)
        + "0a1a0a0661626331323310f1f7271a04000908072006200520042003"), (  #411 (line in Coconut source)
        WithRepeatedSigned([  #414 (line in Coconut source)
                0,  #416 (line in Coconut source)
                -1,  #417 (line in Coconut source)
                1,  #418 (line in Coconut source)
                -2,  #419 (line in Coconut source)
                2,  #420 (line in Coconut source)
                2**30 - 1,  #421 (line in Coconut source)
                -(2**30),  #422 (line in Coconut source)
                2**30,  #423 (line in Coconut source)
                -(2**30) - 1,  #424 (line in Coconut source)
                2**31 - 1,  #425 (line in Coconut source)
                -(2**31)], [  #426 (line in Coconut source)
                0,  #429 (line in Coconut source)
                -1,  #430 (line in Coconut source)
                1,  #431 (line in Coconut source)
                -2,  #432 (line in Coconut source)
                2,  #433 (line in Coconut source)
                2**62 - 1,  #434 (line in Coconut source)
                -(2**62),  #435 (line in Coconut source)
                2**62,  #436 (line in Coconut source)
                -(2**62) - 1,  #437 (line in Coconut source)
                2**63 - 1,  #438 (line in Coconut source)
                -(2**63)]),  #439 (line in Coconut source)
        "0a230001020304feffffff07ffffffff0780808080088180808008feffffff0fffffffff0f"  #442 (line in Coconut source)
        + "123f0001020304feffffffffffffff7fffffffffffffffff7f8080808080808080800181808080"  #443 (line in Coconut source)
        + "808080808001feffffffffffffffff01ffffffffffffffffff01")]  #444 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


@pytest.mark.parametrize("x, encoded", _GOLDEN)  #449 (line in Coconut source)
@_coconut_lazy_annotated  #450 (line in Coconut source)
def test_golden(x, encoded) -> None:  #450 (line in Coconut source)
    """Haskell's files, and its types, from its tests."""  #451 (line in Coconut source)
    assert toLazyByteString(x) == bytes.fromhex(encoded)  #452 (line in Coconut source)
    assert fromByteString(type(x), bytes.fromhex(encoded)) == Right(x)  #453 (line in Coconut source)



class Small(_coconut.NamedTuple("Small", [("a", 'sint64'), ("b", 'str'), ("c", '_coconut.typing.Sequence[int]'), ("d", 'Maybe[bool]'), ("e", 'T.Dict[str, float]'), ("f", 'IntOf32'), ("g", 'Gap')])):  #456 (line in Coconut source)
    __slots__ = ()  #456 (line in Coconut source)
    _coconut_is_data = True  #456 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c', 'd', 'e', 'f', 'g')  #456 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #456 (line in Coconut source)
    def __eq__(self, other):  #456 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #456 (line in Coconut source)
    def __hash__(self):  #456 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #456 (line in Coconut source)
    if not TYPE_CHECKING:  #456 (line in Coconut source)
        a: sint64  #456 (line in Coconut source)
        b: str  #456 (line in Coconut source)
        c: _coconut.typing.Sequence[int]  #456 (line in Coconut source)
        d: Maybe[bool]  #456 (line in Coconut source)
        e: T.Dict[str, float]  #456 (line in Coconut source)
        f: IntOf32  #456 (line in Coconut source)
        g: Gap  #456 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #456 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #456 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #456 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #456 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #456 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c, d, e, f, g,) = _coconut.data_field_getters(7)  #456 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #456 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c', 'd', 'e', 'f', 'g'))  #456 (line in Coconut source)


def test_round_trips() -> None:  #467 (line in Coconut source)
    def there_and_back(x: Small) -> bool:  #468 (line in Coconut source)
        return fromByteString(Small, toLazyByteString(x)) == Right(x) and (  #469 (line in Coconut source)
            J.eitherDecode(Small, J.encode(J.jsonPBOptions, x)) == Right(x))  #470 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(there_and_back, None, lambda: {"Small": lambda: Small, "bool": lambda: bool})  #468 (line in Coconut source)


    assert (isSuccess)(unIO(quickCheckResult(there_and_back)))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trips)  #467 (line in Coconut source)


def test_other_writers() -> None:  #476 (line in Coconut source)
    """What's allowed, although nothing here writes it."""  #477 (line in Coconut source)
    # packed or not, whatever the type says, and in several pieces:
    pieces = (  #479 (line in Coconut source)
        Encode.packedVarints(3, [1, 2])  #480 (line in Coconut source)
        + Encode.int64(3, 3)  #481 (line in Coconut source)
        + Encode.packedVarints(3, [4,]))  #482 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Nested_, pieces)).x.packed == [1, 2, 3, 4]  #484 (line in Coconut source)
    # fields that aren't known, and in another order:
    more = Encode.text(99, "?") + Encode.int32(2, 5) + Encode.text(1, "a")  #486 (line in Coconut source)
    assert fromByteString(Nested_, more) == Right(Nested_("a", 5, [], []))  #487 (line in Coconut source)
    # a message in two pieces is merged:
    twice = Encode.embedded(1, Encode.text(1, "a")) + Encode.embedded(  #489 (line in Coconut source)
        1, Encode.int32(2, 5))  #490 (line in Coconut source)
    assert fromByteString(WithNesting, twice) == Right(  #492 (line in Coconut source)
        WithNesting(Nested_("a", 5, [], [])))  #493 (line in Coconut source)
    # the last of a oneof counts:
    both = Encode.int64(26, 1) + Encode.text(24, "a@b")  #496 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Everything, both)).x.x == Email("a@b")  #497 (line in Coconut source)
    # an entry without its value:
    entry = Encode.embedded(5, Encode.text(1, "k"))  #499 (line in Coconut source)
    assert T.cast(T.Any, fromByteString(Small, entry)).x.e == {"k": 0.0}  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_writers)  #476 (line in Coconut source)


def test_enums() -> None:  #503 (line in Coconut source)
    class Open(_coconut.NamedTuple("Open", [("suit", 'Enumerated[Suit]'), ("suits", '_coconut.typing.Sequence[Enumerated[Suit]]')])):  #504 (line in Coconut source)
        __slots__ = ()  #504 (line in Coconut source)
        _coconut_is_data = True  #504 (line in Coconut source)
        __match_args__ = ('suit', 'suits')  #504 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #504 (line in Coconut source)
        def __eq__(self, other):  #504 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #504 (line in Coconut source)
        def __hash__(self):  #504 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #504 (line in Coconut source)
        if not TYPE_CHECKING:  #504 (line in Coconut source)
            suit: Enumerated[Suit]  #504 (line in Coconut source)
            suits: _coconut.typing.Sequence[Enumerated[Suit]]  #504 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #504 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #504 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #504 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #504 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #504 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #504 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (suit, suits,) = _coconut.data_field_getters(2)  #504 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #504 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Enumerated": lambda: Enumerated, "Suit": lambda: Suit, "_coconut": lambda: _coconut}, data_fields=('suit', 'suits'))  #504 (line in Coconut source)

    five = Encode.int32(1, 5) + Encode.packedVarints(2, [1, 7])  #506 (line in Coconut source)
    assert fromByteString(Open, five) == Right(Open(5, [Spades(), 7]))  #507 (line in Coconut source)
    assert toLazyByteString(Open(5, [Spades(), 7])) == five  #508 (line in Coconut source)
    closed = fromByteString(WithEnum, Encode.int32(1, 5))  #509 (line in Coconut source)
    assert "SomeEnum has nothing with the number 5" in str(T.cast(T.Any, closed).x)  #510 (line in Coconut source)
    assert enumerate_(Gap) == [("NONE", 0), ("THREE", 3)]  #511 (line in Coconut source)
    assert enumerate_(Suit) == [("Hearts", 0), ("Spades", 1), ("Clubs", 2)]  #512 (line in Coconut source)
    assert nameOf(Gap) == "gap"  #513 (line in Coconut source)
    assert toProtoEnumMay(bool, 1) == Just(True)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums)  #503 (line in Coconut source)


def test_own_instances() -> None:  #517 (line in Coconut source)
    class Hex(_coconut.NamedTuple("Hex", [("digits", 'str')])):  #518 (line in Coconut source)
        __slots__ = ()  #518 (line in Coconut source)
        _coconut_is_data = True  #518 (line in Coconut source)
        __match_args__ = ('digits',)  #518 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #518 (line in Coconut source)
        def __eq__(self, other):  #518 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #518 (line in Coconut source)
        def __hash__(self):  #518 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #518 (line in Coconut source)
        if not TYPE_CHECKING:  #518 (line in Coconut source)
            digits: str  #518 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #518 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #518 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #518 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #518 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #518 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (digits,) = _coconut.data_field_getters(1)  #518 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #518 (line in Coconut source)

        @_coconut_tco  #519 (line in Coconut source)
        def __encodeMessage__(self) -> bytes:  #519 (line in Coconut source)
            return _coconut_tail_call_of(Encode.byteString)(  #519 (line in Coconut source)
                1, bytes.fromhex(self.digits))  #520 (line in Coconut source)


        @staticmethod  #523 (line in Coconut source)
        @_coconut_tco  #524 (line in Coconut source)
        def __decodeMessage__(bs: bytes) -> Hex:  #524 (line in Coconut source)
            return _coconut_tail_call_of(Hex)(T.cast(T.Any, _decoded(Decode.one(Decode.byteString, b""), bs)).x.hex())  #525 (line in Coconut source)


        def __toJSONPB__(self, options: J.Options) -> str:  #527 (line in Coconut source)
            return self.digits  #527 (line in Coconut source)


        @staticmethod  #529 (line in Coconut source)
        @_coconut_tco  #530 (line in Coconut source)
        def __parseJSONPB__(v: str) -> Hex:  #530 (line in Coconut source)
            return _coconut_tail_call_of(Hex)(v)  #530 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"bytes": lambda: bytes, "Hex": lambda: Hex, "J": lambda: J, "str": lambda: str}, data_fields=('digits',))  #530 (line in Coconut source)

    class Holder(_coconut.NamedTuple("Holder", [("hex_", 'Hex'), ("more", '_coconut.typing.Sequence[Hex]')])):  #532 (line in Coconut source)
        __slots__ = ()  #532 (line in Coconut source)
        _coconut_is_data = True  #532 (line in Coconut source)
        __match_args__ = ('hex_', 'more')  #532 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #532 (line in Coconut source)
        def __eq__(self, other):  #532 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #532 (line in Coconut source)
        def __hash__(self):  #532 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #532 (line in Coconut source)
        if not TYPE_CHECKING:  #532 (line in Coconut source)
            hex_: Hex  #532 (line in Coconut source)
            more: _coconut.typing.Sequence[Hex]  #532 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #532 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #532 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #532 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #532 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #532 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #532 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (hex_, more,) = _coconut.data_field_getters(2)  #532 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #532 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Hex": lambda: Hex, "_coconut": lambda: _coconut}, data_fields=('hex_', 'more'))  #532 (line in Coconut source)

    x = Holder(Hex("ff00"), [Hex("01"),])  #534 (line in Coconut source)
    assert toLazyByteString(x) == b"\n\x04\n\x02\xff\0\x12\x03\n\x01\x01"  #535 (line in Coconut source)
    assert fromByteString(Holder, toLazyByteString(x)) == Right(x)  #536 (line in Coconut source)
    assert J.encode(J.jsonPBOptions, x) == b'{"hex":"ff00","more":["01"]}'  #537 (line in Coconut source)
    assert J.eitherDecode(Holder, J.encode(J.jsonPBOptions, x)) == Right(x)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_instances)  #517 (line in Coconut source)


def test_mistakes() -> None:  #541 (line in Coconut source)
    class Unwritable(_coconut.NamedTuple("Unwritable", [("x", 'complex')])):  #542 (line in Coconut source)
        __slots__ = ()  #542 (line in Coconut source)
        _coconut_is_data = True  #542 (line in Coconut source)
        __match_args__ = ('x',)  #542 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
        def __eq__(self, other):  #542 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
        def __hash__(self):  #542 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
        if not TYPE_CHECKING:  #542 (line in Coconut source)
            x: complex  #542 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #542 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"complex": lambda: complex}, data_fields=('x',))  #542 (line in Coconut source)

    assert "MessageField" in str(raised(lambda: toLazyByteString(Unwritable(1j))))  #544 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLazyByteString(Trivial(2**31))), OverflowError)  #545 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLazyByteString(def_(Everything)._replace(g=-1))), (  #546 (line in Coconut source)
        OverflowError))  #547 (line in Coconut source)
    assert fromByteString(Trivial, b"\n\0") == Left(Decode.WireTypeError(  #549 (line in Coconut source)
        "Wrong wiretype. Expected varint but got LengthDelimitedField(value=b'')"))  #550 (line in Coconut source)
    assert fromB64(Trivial, b"CHs") == Right(Trivial(123))  #552 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mistakes)  #541 (line in Coconut source)


def test_json() -> None:  #558 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, _FULL)) == json.loads(_FULL_JSON)  #559 (line in Coconut source)
    assert J.eitherDecode(Everything, _FULL_JSON) == Right(_FULL)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #558 (line in Coconut source)


class Names(_coconut.NamedTuple("Names", [("first_name", 'str'), ("lastName_", '_coconut.typing.Union[T.Annotated[str, ProtoField(name="LAST")]]'), ("pick", '_coconut.typing.Optional[Contact]')])):  #563 (line in Coconut source)
    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ('first_name', 'lastName_', 'pick')  #563 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        first_name: str  #563 (line in Coconut source)
        lastName_: T.Annotated[str, ProtoField(name="LAST")]  #563 (line in Coconut source)
        pick: _coconut.typing.Optional[Contact]  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first_name, lastName_, pick,) = _coconut.data_field_getters(3)  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first_name', 'lastName_', 'pick'))  #563 (line in Coconut source)


def test_json_options() -> None:  #570 (line in Coconut source)
    x = Names("Ada", "", Email("a@b"))  #571 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, x)) == {  #572 (line in Coconut source)
        "firstName": "Ada",  #573 (line in Coconut source)
        "email": "a@b"}  #574 (line in Coconut source)
    assert json.loads(J.encode(J.defaultOptions, x)) == {  #576 (line in Coconut source)
        "firstName": "Ada", "LAST": "", "pick": {"email": "a@b"}}  #577 (line in Coconut source)
    kept = J.Options(True, False, True)  #579 (line in Coconut source)
    assert json.loads(J.encode(kept, x)) == {  #580 (line in Coconut source)
        "first_name": "Ada",  #581 (line in Coconut source)
        "LAST": "",  #582 (line in Coconut source)
        "email": "a@b"}  #583 (line in Coconut source)
    assert [  #585 (line in Coconut source)
        J.eitherDecode(Names, J.encode(options, x))  #586 (line in Coconut source)
        for options in (J.jsonPBOptions, J.defaultOptions, kept)  #587 (line in Coconut source)
        ] == [Right(x),] * 3  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_options)  #570 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def _read(tp: T.Any, v: T.Any) -> T.Any:  #591 (line in Coconut source)
    return _coconut_tail_call_of(J.eitherDecode)(tp, json.dumps(v))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #591 (line in Coconut source)


def test_json_reading() -> None:  #594 (line in Coconut source)
    base = def_(Everything)  #595 (line in Coconut source)
    accepted: T.List[(_coconut.typing.Tuple[T.Dict[str, T.Any], T.Dict[str, T.Any]])] = [(  #596 (line in Coconut source)
            {"a": "5", "b": 6, "d": "7", "l": "1e3", "k": 3},  #598 (line in Coconut source)
            dict(a=5, b=6, d=7, l=1000.0, k=3.0)),  #599 (line in Coconut source)
        ({"a": 5.0, "o": "_-8", "p": 1}, dict(a=5, o=b"\xff\xef", p=Spades())),  #601 (line in Coconut source)
        ({"l": "-Infinity", "r": None, "p": None}, dict(l=float("-inf"))), (  #602 (line in Coconut source)
            {"y": "2024-02-29T14:30:00.5+02:00", "z": "-1.5s"},  #604 (line in Coconut source)
            dict(y=moment(1709209800500000000), z=NominalDiffTime(-1500000000 * 1000)))]  #605 (line in Coconut source)
    assert [_read(Everything, given) for given, _ in accepted] == [  #608 (line in Coconut source)
        Right(base._replace(**expected)) for _, expected in accepted]  #609 (line in Coconut source)
    rejected: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #611 (line in Coconut source)
        ([], "expected an object for Everything, but got []"),  #612 (line in Coconut source)
        ({"a": 1.5}, "a: expected an integer, but got 1.5"),  #613 (line in Coconut source)
        ({"a": 2**31}, "a: 2147483648 doesn't fit into 32 bits"),  #614 (line in Coconut source)
        ({"a": True}, "a: expected a number, but got True"),  #615 (line in Coconut source)
        ({"m": 1}, "m: expected true or false, but got 1"),  #616 (line in Coconut source)
        ({"s": ["a", 1]}, "s: [1]: expected a string, but got 1"), (  #617 (line in Coconut source)
            {"w": {"kids": [{"name": 1},]}},  #619 (line in Coconut source)
            "w: kids: [0]: name: expected a string, but got 1"), (  #620 (line in Coconut source)
            {"p": "Diamonds"},  #623 (line in Coconut source)
            "p: expected one of Hearts, Spades, Clubs, but got 'Diamonds'"),  #624 (line in Coconut source)
        ({"o": "%"}, "o: expected a string in base 64, but got '%'"), (  #626 (line in Coconut source)
            {"y": "today"},  #628 (line in Coconut source)
            "y: expected a moment such as 2024-02-29T12:30:00.5Z, but got 'today'"),  #629 (line in Coconut source)
        ({"z": 1}, "z: expected a duration such as 1.5s, but got 1"),  #631 (line in Coconut source)
        ({"v": []}, "v: expected an object, but got []"),  #632 (line in Coconut source)
        ({"r": {}}, "r: expected an array, but got {}")]  #633 (line in Coconut source)
    assert [_read(Everything, given) for given, _ in rejected] == [  #635 (line in Coconut source)
        Left(problem) for _, problem in rejected]  #636 (line in Coconut source)


# .proto files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_reading)  #594 (line in Coconut source)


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
"""  #688 (line in Coconut source)


def proto(s: str) -> D.DotProto:  #691 (line in Coconut source)
    _coconut_case_match_to_0 = D.parseProto(s)  #692 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #693 (line in Coconut source)
    if TYPE_CHECKING:  #693 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #693 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #693 (line in Coconut source)
        x = _coconut.unmatched  #693 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #693 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #693 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #693 (line in Coconut source)
            _coconut_case_match_check_0 = True  #693 (line in Coconut source)
    if _coconut_case_match_check_0:  #693 (line in Coconut source)
        x = _coconut_match_set_name_x  #693 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #693 (line in Coconut source)
        return x  #694 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #695 (line in Coconut source)
        if TYPE_CHECKING:  #695 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #695 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #695 (line in Coconut source)
            problem = _coconut.unmatched  #695 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #695 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #695 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #695 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #695 (line in Coconut source)
                _coconut_case_match_check_0 = True  #695 (line in Coconut source)
        if _coconut_case_match_check_0:  #695 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #695 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #695 (line in Coconut source)
            raise AssertionError(str(problem))  #696 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #692 (line in Coconut source)
        if TYPE_CHECKING:  #692 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #692 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #692 (line in Coconut source)
                _coconut.match_already_handled()  #692 (line in Coconut source)
            else:  #692 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #692 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #692 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(proto)  #691 (line in Coconut source)


def test_parsing() -> None:  #699 (line in Coconut source)
    parsed = proto(_PROTO)  #700 (line in Coconut source)
    assert D.toProtoFileDef(parsed) == _PROTO.replace(  #701 (line in Coconut source)
        r'"com.\x41\102c" "def\n"', r'"com.ABcdef\n"')  #702 (line in Coconut source)
    assert parsed.protoPackage == D.Dots(("shop", "v1"))  #704 (line in Coconut source)
    assert parsed.protoImports == (  #705 (line in Coconut source)
        D.DotProtoImport("public", "google/protobuf/any.proto"),)  #706 (line in Coconut source)
    assert parsed.protoDefinitions[0] == D.DotProtoMessage("", D.Single("Extra"), (  #708 (line in Coconut source)
        D.DotProtoMessageField(D.DotProtoField(1, D.Prim(D.Int32()), D.Single("n"))),))  #709 (line in Coconut source)
    loose = """/* a comment */ syntax = 'proto3'; // another
    ;; message /* here */ A{;int32 a=0x1;;oneof b { } } extend google.protobuf.FieldOptions {
    string my_opt = 50001; } ;"""  #713 (line in Coconut source)
    assert D.toProtoFileDef(proto(loose)) == """syntax = "proto3";
message A {
  int32 a = 1;
  oneof b {
  }
}
"""  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing)  #699 (line in Coconut source)


def test_parse_errors() -> None:  #723 (line in Coconut source)
    wrong = [  #724 (line in Coconut source)
        "message A {}",  #725 (line in Coconut source)
        'syntax = "proto2";',  #726 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a; }',  #727 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a = 1x; }',  #728 (line in Coconut source)
        'syntax = "proto3"; message A { int32 a = 1;',  #729 (line in Coconut source)
        'syntax = "proto3"; messageA {}',  #730 (line in Coconut source)
        'syntax = "proto3"; option a = "\n";']  #731 (line in Coconut source)
    assert all(((isinstance)(D.parseProto(s), Left) for s in wrong))  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_errors)  #723 (line in Coconut source)


def test_rendering_options() -> None:  #736 (line in Coconut source)
    options = D.RenderingOptions(  #737 (line in Coconut source)
        roSelectorName=lambda message_name, name, number: f"{D.identifierText(name)}_{number}",  #738 (line in Coconut source)
        roEnumMemberName=lambda enum_name, name: (  #739 (line in Coconut source)
            f"{D.identifierText(enum_name)}_{D.identifierText(name)}"))  #740 (line in Coconut source)
    defs = [message(Trivial), enum(Suit)]  #743 (line in Coconut source)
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
"""  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering_options)  #736 (line in Coconut source)


@protoNamed("order", comment="What someone\nwants.")  #757 (line in Coconut source)
class Order(_coconut.NamedTuple("Order", [("itemName", '_coconut.typing.Union[T.Annotated[str, ProtoField(3, name="item_name", comment="as on the shelf")]]'), ("amounts", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[sint32], ProtoField(packed=False)]]'), ("to", '_coconut.typing.Optional[Contact]'), ("when", 'UTCTime'), ("gap", '_coconut.typing.Optional[Gap]'), ("note", 'StringValue'), ("prices", 'T.Mapping[str, float32]')])):  #758 (line in Coconut source)
    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('itemName', 'amounts', 'to', 'when', 'gap', 'note', 'prices')  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        itemName: T.Annotated[str, ProtoField(3, name="item_name", comment="as on the shelf")]  #758 (line in Coconut source)
        amounts: T.Annotated[_coconut.typing.Sequence[sint32], ProtoField(packed=False)]  #758 (line in Coconut source)
        to: _coconut.typing.Optional[Contact]  #758 (line in Coconut source)
        when: UTCTime  #758 (line in Coconut source)
        gap: _coconut.typing.Optional[Gap]  #758 (line in Coconut source)
        note: StringValue  #758 (line in Coconut source)
        prices: T.Mapping[str, float32]  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemName, amounts, to, when, gap, note, prices,) = _coconut.data_field_getters(7)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemName', 'amounts', 'to', 'when', 'gap', 'note', 'prices'))  #758 (line in Coconut source)


def test_definitions() -> None:  #771 (line in Coconut source)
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
"""  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definitions)  #771 (line in Coconut source)


def test_generate(monkeypatch) -> None:  #802 (line in Coconut source)
    code = compileDotProto("shop.proto", proto(_PROTO))  #803 (line in Coconut source)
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
""" in code, TYPE_CHECKING or _coconut_assert_msg('"""\ndata Outer(\n    n: Outer_Nested? = None,\n    m: T.Annotated[Outer_Nested?, ProtoField(3)] = None,\n    messages: T.Mapping[str, Enumerated[Outer_Nested_E]] = frozendict(),\n    optional_thing: Outer_Nested[] = [],\n    string: str? = None,\n    pick: OuterPick? = None,\n    message: T.Annotated[int32, ProtoField(12, jsonName=\'said\')] = 0,\n    from_: T.Annotated[int32[], ProtoField(14, name=\'from\', packed=False)] = [],\n)\n""" in code', 'code', code)  #815 (line in Coconut source)
    assert """
data Shop(
    Go: Outer$[] -> IO[Extra],
    Og: Outer -> IO[Extra$[]],
)
""" in code, TYPE_CHECKING or _coconut_assert_msg('"""\ndata Shop(\n    Go: Outer$[] -> IO[Extra],\n    Og: Outer -> IO[Extra$[]],\n)\n""" in code', 'code', code)  #821 (line in Coconut source)
    made = compiled(monkeypatch, code)  #822 (line in Coconut source)
    Outer = made["Outer"]  #823 (line in Coconut source)
    assert enumerate_(made["Outer_Nested_E"]) == [  #824 (line in Coconut source)
        ("A", 0),  #825 (line in Coconut source)
        ("B", 1),  #826 (line in Coconut source)
        ("C", 1),  #827 (line in Coconut source)
        ("D", -5)]  #828 (line in Coconut source)
    x = Outer(  #830 (line in Coconut source)
        m=made["Outer_Nested"](made["Outer_Nested_ED"]()),  #831 (line in Coconut source)
        messages={"k": made["Outer_Nested_EB"](), "l": 9},  #832 (line in Coconut source)
        pick=made["OuterPickB"](Any("t", b"v")),  #833 (line in Coconut source)
        message=3,  #834 (line in Coconut source)
        from_=[1, 2])  #835 (line in Coconut source)
    assert fromByteString(Outer, toLazyByteString(x)) == Right(x)  #837 (line in Coconut source)
    assert Outer() == def_(Outer)  #838 (line in Coconut source)
    assert json.loads(J.encode(J.jsonPBOptions, x))["said"] == 3  #839 (line in Coconut source)
    # (the types say what the file did, apart from names that were nested)
    assert "  oneof pick {\n    string a = 7;\n    Any b = 8;\n  }\n" in D.toProtoFileDef(  #841 (line in Coconut source)
        D.packageFromDefs("p", definitions(Outer)))  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate)  #802 (line in Coconut source)


def test_generate_files(monkeypatch, tmp_path) -> None:  #846 (line in Coconut source)
    (tmp_path / "in" / "a_b").mkdir(parents=True)  #847 (line in Coconut source)
    write = lambda path, text: (tmp_path / "in" / path).write_text(  #848 (line in Coconut source)
        'syntax = "proto3";' + text)  #849 (line in Coconut source)
    write("a_b/far.proto", "package a.far; message Far { int32 x = 1; }")  #851 (line in Coconut source)
    write(  #852 (line in Coconut source)
        "near.proto", 'package a; import public "a_b/far.proto"; enum List { NONE = 0; }')  #853 (line in Coconut source)
    write("main.proto", """package a.b;
        import "near.proto"; import "google/protobuf/timestamp.proto";
        message Main { far.Far far = 1; repeated List lists = 2; optional int64 n = 3;
            google.protobuf.Timestamp at = 4; google.protobuf.BoolValue sure = 5; }""")  #858 (line in Coconut source)
    out = tmp_path / "out"  #859 (line in Coconut source)
    args = lambda path: CompileArgs([str(tmp_path / "in"),], path, str(out), "gen.")  #860 (line in Coconut source)
    assert [  #861 (line in Coconut source)
        unIO(compileDotProtoFile(args(path)))  #862 (line in Coconut source)
        for path in ("a_b/far.proto", "near.proto", "main.proto")  #863 (line in Coconut source)
        ] == [Right(()),] * 3  #864 (line in Coconut source)
    main = (out / "Main.coco").read_text(encoding="utf-8")  #865 (line in Coconut source)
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
''', TYPE_CHECKING or _coconut_assert_msg('main == \'\'\'"""Types from main.proto."""\n\nfrom gen.AB.Far import Far\nfrom gen.Near import List\nfrom prelude.Data.Time.Clock import UTCTime\nfrom prelude.Proto3.Suite.Types import BoolValue, Enumerated\n\n\ndata Main(\n    far: Far? = None,\n    lists: Enumerated[List][] = [],\n    n: int? = None,\n    at: UTCTime? = None,\n    sure: BoolValue = None,\n)\n\'\'\'', 'main', main)  #881 (line in Coconut source)
    consume(  #882 (line in Coconut source)
        (compiled(monkeypatch, (out / path).read_text(encoding="utf-8"), name)  #883 (line in Coconut source)
        for path, name in (("AB/Far.coco", "gen.AB.Far"), ("Near.coco", "gen.Near"))))  #884 (line in Coconut source)
    Main = compiled(monkeypatch, main)["Main"]  #886 (line in Coconut source)
    x = Main(n=3, at=moment(5), sure=False)  #887 (line in Coconut source)
    assert fromByteString(Main, toLazyByteString(x)) == Right(x)  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate_files)  #846 (line in Coconut source)


def test_generate_errors(tmp_path) -> None:  #891 (line in Coconut source)
    go = lambda text: raised(lambda: compileDotProto("x", proto('syntax = "proto3"; ' + text)))  #892 (line in Coconut source)
    assert str(go("message A { B b = 1; }")) == "there's no B in A"  #893 (line in Coconut source)
    assert "first value" in str(go("enum A { B = 1; }"))  #894 (line in Coconut source)
    args = CompileArgs([str(tmp_path),], "none.proto", str(tmp_path))  #895 (line in Coconut source)
    assert "can't find none.proto" in str(  #896 (line in Coconut source)
        T.cast(T.Any, unIO(compileDotProtoFile(args))).x)  #897 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(compileDotProtoFileOrDie(args))), CompileError)  #899 (line in Coconut source)
    assert moduleName("foo/bar_baz.proto") == "Foo.BarBaz"  #900 (line in Coconut source)
    assert typeLikeName("fooBar") == "FooBar"  #901 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generate_errors)  #891 (line in Coconut source)
