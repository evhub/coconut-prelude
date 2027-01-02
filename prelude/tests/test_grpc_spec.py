#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa3874c7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_grpc_spec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

from prelude.base.types import ErrorCall  #1 (line in Coconut source)
from prelude.base.types import Just  #1 (line in Coconut source)
from prelude.base.types import Left  #1 (line in Coconut source)
from prelude.base.types import Right  #1 (line in Coconut source)
from prelude.base.types import nothing  #1 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #2 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #3 (line in Coconut source)
import prelude.Network.GRPC.Spec.Compression as Compr  #4 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import CustomMetadata  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import buildCustomMetadata  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import parseBinaryValue  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import parseCustomMetadata  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import safeCustomMetadata  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import safeHeaderName  #5 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentTypeDefault  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentTypeOverride  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import DoNotRetry  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import MessageTypeDefault  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ProperTrailers  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import RequestHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ResponseHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import RetryAfter  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildProperTrailers  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildRequestHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildResponseHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import parseProperTrailers  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import parseRequestHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import parseResponseHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import prettyInvalidHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import statusInvalidHeaders  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import InboundMeta  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import OutboundMeta  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import buildMessage  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import parseMessage  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.PercentEncoding import decode  #34 (line in Coconut source)
from prelude.Network.GRPC.Spec.PercentEncoding import encode  #34 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import Protobuf  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RawRpc  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import rpcPath  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcAborted  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnauthenticated  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import fromGrpcError  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import fromGrpcStatus  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import toGrpcError  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import toGrpcStatus  #36 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Hour  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Microsecond  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Millisecond  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Minute  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Nanosecond  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Second  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import buildTimeout  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import parseTimeout  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import timeoutFromMicro  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import timeoutToMicro  #44 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import TraceContext  #57 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import buildTraceContext  #57 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import parseTraceContext  #57 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #60 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #60 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #60 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)
import pytest  #62 (line in Coconut source)


class Ping(_coconut.collections.namedtuple("Ping", ())):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)



rpc = Protobuf("test.Service", "Method", Ping, Ping)._replace(  #68 (line in Coconut source)
    rpcMessageType=Just(b"test.Ping"))  #69 (line in Coconut source)


def test_timeouts() -> None:  #73 (line in Coconut source)
    cases = [  #74 (line in Coconut source)
        (Timeout(Hour(), 1), b"1H", 3600000000),  #75 (line in Coconut source)
        (Timeout(Minute(), 2), b"2M", 120000000),  #76 (line in Coconut source)
        (Timeout(Second(), 30), b"30S", 30000000),  #77 (line in Coconut source)
        (Timeout(Millisecond(), 5), b"5m", 5000),  #78 (line in Coconut source)
        (Timeout(Microsecond(), 7), b"7u", 7),  #79 (line in Coconut source)
        (Timeout(Nanosecond(), 1001), b"1001n", 2)]  #80 (line in Coconut source)
    assert [buildTimeout(t) for t, _, _ in cases] == [bs for _, bs, _ in cases]  #82 (line in Coconut source)
    assert [parseTimeout(bs) for _, bs, _ in cases] == [Right(t) for t, _, _ in cases]  #83 (line in Coconut source)
    assert [timeoutToMicro(t) for t, _, _ in cases] == [n for _, _, n in cases]  #84 (line in Coconut source)
    wrong = [b"", b"5", b"S", b"5X", b"-5S", b"123456789S", b"5 S"]  #85 (line in Coconut source)
    assert all([(isinstance)(parseTimeout(bs), Left) for bs in wrong])  #86 (line in Coconut source)
    assert (isinstance)(raised(lambda: Timeout(Second(), 10**8)), ErrorCall)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts)  #73 (line in Coconut source)


def test_timeouts_from_microseconds() -> None:  #90 (line in Coconut source)
    def holds(micros: int) -> bool:  #91 (line in Coconut source)
        back = timeoutToMicro(timeoutFromMicro(micros))  #92 (line in Coconut source)
        return micros <= back <= micros * 1.0001 + 1  #93 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #91 (line in Coconut source)


    assertProperty(forAll(choose((0, 10**13)), holds))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts_from_microseconds)  #90 (line in Coconut source)


def test_percent_encoding() -> None:  #98 (line in Coconut source)
    cases = [("plain text!", b"plain text!"), ("100%", b"100%25"), ("é\n", b"%C3%A9%0A")]  #99 (line in Coconut source)
    assert [encode(text) for text, _ in cases] == [bs for _, bs in cases]  #100 (line in Coconut source)
    assert [decode(bs) for _, bs in cases] == [Right(text) for text, _ in cases]  #101 (line in Coconut source)
    assert (isinstance)(decode(b"%ff"), Left)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_percent_encoding)  #98 (line in Coconut source)


def test_header_names() -> None:  #105 (line in Coconut source)
    good = ["x", "x-y_z.1", "some-bin"]  #106 (line in Coconut source)
    assert [safeHeaderName(name) for name in good] == [Just(name) for name in good]  #107 (line in Coconut source)
    bad = ["", "X", "a b", "grpc-x", "te", "content-type", "user-agent", "é"]  #108 (line in Coconut source)
    assert {safeHeaderName(name) for name in bad} == {nothing}  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header_names)  #105 (line in Coconut source)


def test_custom_metadata() -> None:  #112 (line in Coconut source)
    binary = CustomMetadata("a-bin", b"\xfb\xff")  #113 (line in Coconut source)
    assert buildCustomMetadata(binary) == (mk(b"a-bin"), b"+/8")  #114 (line in Coconut source)
    assert parseCustomMetadata((mk(b"a-bin"), b"+/8=")) == Right(binary)  #115 (line in Coconut source)
    assert (isinstance)(parseCustomMetadata((mk(b"a-bin"), b"*")), Left)  #116 (line in Coconut source)
    assert CustomMetadata("a", b"  x ") == CustomMetadata("a", b"x")  #117 (line in Coconut source)
    assert safeCustomMetadata("a", b"\x01") == nothing  #118 (line in Coconut source)
    assert parseBinaryValue(b"") == Right(b"")  #119 (line in Coconut source)
    assert (isinstance)(raised(lambda: CustomMetadata("Grpc", b"")), ErrorCall)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_custom_metadata)  #112 (line in Coconut source)


def test_messages() -> None:  #123 (line in Coconut source)
    meta = OutboundMeta()  #124 (line in Coconut source)
    plain = buildMessage(Compr.noCompression, meta, b"abc")  #125 (line in Coconut source)
    assert plain == b"\0\0\0\0\3abc", TYPE_CHECKING or _coconut_assert_msg('plain == b"\\0\\0\\0\\0\\3abc"', 'plain', plain)  #126 (line in Coconut source)
    long = b"a" * 1000  #127 (line in Coconut source)
    squeezed = buildMessage(Compr.gzip, meta, long)  #128 (line in Coconut source)
    assert squeezed[0] == 1 and len(squeezed) < 100  #129 (line in Coconut source)
    assert buildMessage(Compr.gzip, OutboundMeta(False), long)[0] == 0  #130 (line in Coconut source)
    assert buildMessage(Compr.gzip, meta, b"abc") == plain  # (it'd be longer)  #131 (line in Coconut source)
    parse = _coconut_partial(parseMessage, Compr.gzip)  #132 (line in Coconut source)
    assert parse(plain + squeezed) == Just(  #133 (line in Coconut source)
        (Right((InboundMeta(nothing, 3), b"abc")), squeezed))  #134 (line in Coconut source)
    assert parse(squeezed) == Just(  #136 (line in Coconut source)
        (Right((InboundMeta(Just(len(squeezed) - 5), 1000), long)), b""))  #137 (line in Coconut source)
    assert {parse(plain[:n]) for n in range(len(plain))} == {nothing}  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages)  #123 (line in Coconut source)


def test_compression_is_negotiated() -> None:  #142 (line in Coconut source)
    ours = Compr.chooseFirst([Compr.gzip, Compr.deflate])  #143 (line in Coconut source)
    assert ours.choose(["deflate", "gzip"]).compressionId == "gzip"  #144 (line in Coconut source)
    assert ours.choose(["deflate",]).compressionId == "deflate"  #145 (line in Coconut source)
    assert ours.choose(["br",]).compressionId == "identity"  #146 (line in Coconut source)
    assert Compr.insist(Compr.gzip).choose(["identity",]).compressionId == "gzip"  #147 (line in Coconut source)
    assert [  #148 (line in Coconut source)
        x.decompress(x.compress(b"some" * 9)) for x in Compr.allSupportedCompression  #149 (line in Coconut source)
        ] == [b"some" * 9,] * len(Compr.allSupportedCompression)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compression_is_negotiated)  #142 (line in Coconut source)


def test_trace_contexts() -> None:  #153 (line in Coconut source)
    # (the example of OpenCensus' specification)
    encoded = bytes([  #155 (line in Coconut source)
        0, 0, *range(64, 80), 1, *range(97, 105), 2, 1])  #156 (line in Coconut source)
    context = TraceContext(  #158 (line in Coconut source)
        Just(bytes(range(64, 80))), Just(bytes(range(97, 105))), Just(True))  #159 (line in Coconut source)
    assert buildTraceContext(context) == encoded  #161 (line in Coconut source)
    assert parseTraceContext(encoded) == Right(context)  #162 (line in Coconut source)
    assert parseTraceContext(b"\0") == Right(TraceContext())  #163 (line in Coconut source)
    assert (isinstance)(parseTraceContext(b"\1"), Left)  #164 (line in Coconut source)
    assert (isinstance)(parseTraceContext(b"\0\0ab"), Left)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trace_contexts)  #153 (line in Coconut source)


def test_statuses() -> None:  #168 (line in Coconut source)
    assert [fromGrpcError(fromJust(toGrpcError(n))) for n in range(1, 17)] == list(  #169 (line in Coconut source)
        range(1, 17))  #170 (line in Coconut source)
    assert [toGrpcError(n) for n in (0, 17)] == [nothing, nothing]  #172 (line in Coconut source)
    assert toGrpcStatus(0) == Just(nothing)  #173 (line in Coconut source)
    assert fromGrpcStatus(Just(GrpcAborted())) == 10  #174 (line in Coconut source)
    assert toGrpcStatus(16) == Just(Just(GrpcUnauthenticated()))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statuses)  #168 (line in Coconut source)


def test_request_headers() -> None:  #178 (line in Coconut source)
    headers = RequestHeaders(  #179 (line in Coconut source)
        requestTimeout=Just(Timeout(Second(), 5)),  #180 (line in Coconut source)
        requestCompression=Just("gzip"),  #181 (line in Coconut source)
        requestAcceptCompression=Just(("gzip", "identity")),  #182 (line in Coconut source)
        requestContentType=Just(ContentTypeDefault()),  #183 (line in Coconut source)
        requestMessageType=Just(MessageTypeDefault()),  #184 (line in Coconut source)
        requestUserAgent=Just(b"me/1"),  #185 (line in Coconut source)
        requestIncludeTE=True,  #186 (line in Coconut source)
        requestTraceContext=Just(TraceContext(traceContextOptions=Just(False))),  #187 (line in Coconut source)
        requestPreviousRpcAttempts=Just(2),  #188 (line in Coconut source)
        requestMetadata=(CustomMetadata("a", b"1"), CustomMetadata("b-bin", b"\0")))  #189 (line in Coconut source)
    built = buildRequestHeaders(rpc, headers)  #191 (line in Coconut source)
    assert dict(built) == {  #192 (line in Coconut source)
        mk(name): value for name, value in [  #193 (line in Coconut source)
            (b"grpc-timeout", b"5S"),  #194 (line in Coconut source)
            (b"grpc-encoding", b"gzip"),  #195 (line in Coconut source)
            (b"grpc-accept-encoding", b"gzip,identity"),  #196 (line in Coconut source)
            (b"content-type", b"application/grpc+proto"),  #197 (line in Coconut source)
            (b"grpc-message-type", b"test.Ping"),  #198 (line in Coconut source)
            (b"user-agent", b"me/1"),  #199 (line in Coconut source)
            (b"te", b"trailers"),  #200 (line in Coconut source)
            (b"grpc-trace-bin", b"AAIA"),  #201 (line in Coconut source)
            (b"grpc-previous-rpc-attempts", b"2"),  #202 (line in Coconut source)
            (b"a", b"1"),  #203 (line in Coconut source)
            (b"b-bin", b"AA")]}  #204 (line in Coconut source)
    assert parseRequestHeaders(rpc, built) == headers  #207 (line in Coconut source)
    assert rpcPath(rpc) == b"/test.Service/Method"  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_headers)  #178 (line in Coconut source)


def test_content_types() -> None:  #211 (line in Coconut source)
    read = lambda value: parseRequestHeaders(rpc, [(mk(b"content-type"), value),])  #212 (line in Coconut source)
    assert (isinstance)(read(b"application/grpc").requestContentType, Just)  #213 (line in Coconut source)
    assert read(b"application/grpc+proto").requestContentType == Just(  #214 (line in Coconut source)
        ContentTypeDefault())  #215 (line in Coconut source)
    assert read(b"application/grpc+json").requestContentType == Just(  #217 (line in Coconut source)
        ContentTypeOverride(b"application/grpc+json"))  #218 (line in Coconut source)
    wrong = read(b"text/html").requestInvalid  #220 (line in Coconut source)
    assert len(wrong) == 1  #221 (line in Coconut source)
    assert statusInvalidHeaders(wrong).statusCode == 415  #222 (line in Coconut source)
    assert b"text/html" in prettyInvalidHeaders(wrong)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_content_types)  #211 (line in Coconut source)


def test_response_headers() -> None:  #226 (line in Coconut source)
    raw = RawRpc("Test", "raw")  #227 (line in Coconut source)
    headers = ResponseHeaders(  #228 (line in Coconut source)
        responseCompression=Just("gzip"),  #229 (line in Coconut source)
        responseAcceptCompression=Just(("gzip",)),  #230 (line in Coconut source)
        responseContentType=Just(ContentTypeDefault()),  #231 (line in Coconut source)
        responseTrailerNames=Just(("a", "b")),  #232 (line in Coconut source)
        responseMetadata=(CustomMetadata("x", b"y"),))  #233 (line in Coconut source)
    assert parseResponseHeaders(raw, buildResponseHeaders(raw, headers)) == Right(  #235 (line in Coconut source)
        headers)  #236 (line in Coconut source)
    assert (isinstance)(parseResponseHeaders(raw, []), Left)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_response_headers)  #226 (line in Coconut source)


@pytest.mark.parametrize("trailers", [  #241 (line in Coconut source)
    ProperTrailers(),  #242 (line in Coconut source)
    ProperTrailers(Just(GrpcAborted()), Just("why é%"), Just(b"\0\1")),  #243 (line in Coconut source)
    ProperTrailers(properTrailersPushback=Just(RetryAfter(50))),  #244 (line in Coconut source)
    ProperTrailers(properTrailersPushback=Just(DoNotRetry())),  #245 (line in Coconut source)
    ProperTrailers(properTrailersMetadata=(CustomMetadata("x-bin", b"y"),))])  #246 (line in Coconut source)
def test_trailers(trailers):  #248 (line in Coconut source)
    assert parseProperTrailers(rpc, buildProperTrailers(trailers)) == trailers  #249 (line in Coconut source)
