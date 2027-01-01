#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x481afa8f

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_dns.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Network.DNS (the dns package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from random import Random  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import show  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.foldable import mapM  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #16 (line in Coconut source)
from prelude.Control.Exception import bracket  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.IP import IPv4  #20 (line in Coconut source)
from prelude.Data.IP import IPv6  #20 (line in Coconut source)
from prelude.Data.IP import makeAddrRange  #20 (line in Coconut source)
from prelude.Data.IP import toIPv4  #20 (line in Coconut source)
from prelude.Data.IP import toIPv6  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.DNS")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Network.DNS import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeDNSFlags  #22 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeDNSHeader  #22 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeDomain  #22 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeMailbox  #22 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeResourceRecord  #22 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeResourceRecordAt  #22 (line in Coconut source)
from prelude.Network.DNS.Encode import encodeDNSFlags  #30 (line in Coconut source)
from prelude.Network.DNS.Encode import encodeDNSHeader  #30 (line in Coconut source)
from prelude.Network.DNS.Encode import encodeDomain  #30 (line in Coconut source)
from prelude.Network.DNS.Encode import encodeMailbox  #30 (line in Coconut source)
from prelude.Network.DNS.Encode import encodeResourceRecord  #30 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Network.DNS.IO")  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Network.DNS.IO import *  # NOQA (all of it is tested)  #37 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #38 (line in Coconut source)
from prelude.Network.Socket import Datagram  #38 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #38 (line in Coconut source)
from prelude.Network.Socket import Socket  #38 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #38 (line in Coconut source)
from prelude.Network.Socket import Stream  #38 (line in Coconut source)
from prelude.Network.Socket import accept  #38 (line in Coconut source)
from prelude.Network.Socket import bind  #38 (line in Coconut source)
from prelude.Network.Socket import close  #38 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #38 (line in Coconut source)
from prelude.Network.Socket import listen  #38 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #38 (line in Coconut source)
from prelude.Network.Socket import socket  #38 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #38 (line in Coconut source)
from prelude.tests.helpers import raised  #54 (line in Coconut source)


# Messages from real servers, from the package's own tests:

_double_pointer = "f7eb8500000100010007000404736563330561706e696303636f6d0000010001c00c0001000100001c200004ca0c1c8cc0110002000100001c20000f036e73310561706e6963036e657400c0300002000100001c200006036e7333c040c0300002000100001c200006036e7334c040c0300002000100001c20001004736563310561706e696303636f6d00c0300002000100001c20001704736563310761757468646e730472697065036e657400c0300002000100001c20001004736563320561706e696303636f6d00c0300002000100001c2000070473656333c0bfc07b0001000100001c200004ca0c1d3bc07b001c000100001c20001020010dc02001000a4608000000000059c0ba0001000100001c200004ca0c1d3cc0d6001c000100001c20001020010dc0000100004777000000000140"  #59 (line in Coconut source)
_txt = "463181800001000100000000076e69636f6c6173046b766462076e647072696d6102696f0000100001c00c0010000100000e10000d0c6e69636f6c61732e6b766462"  #60 (line in Coconut source)
_dname = "b3c0818000010005000200010377777706376b616e616c02636f02696c0000010001c0100027000100000003000c0769737261656c3702727500c00c0005000100000003000603777777c02ec046000500010000255b0002c02ec02e000100010000003d000451daf938c02e000100010000003d0004c33ce84ac02e000200010005412b000c036e7332026137036f726700c02e000200010005412b0006036e7331c08a0000291000000000000000"  #61 (line in Coconut source)
_mx = "f03681800001000100000001036d6577036f726700000f0001c00c000f000100000df10009000a046d61696cc00c0000291000000000000000"  #62 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #65 (line in Coconut source)

def _right(x: Either[T.Any, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #65 (line in Coconut source)
    assert (isinstance)(x, Right), x  #66 (line in Coconut source)
    return x.x  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #65 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _is_decode_error(x: Either[DNSError, T.Any]) -> bool:  #70 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        return (isinstance)(x, Left) and (isinstance)(x.x, DecodeError)  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, Left)  #71 (line in Coconut source)
        if not _coconut_tail_operand_0:  #71 (line in Coconut source)
            return _coconut_tail_operand_0  #71 (line in Coconut source)
        return _coconut_tail_call_of((isinstance))(x.x, DecodeError)  #71 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_decode_error)  #70 (line in Coconut source)


@pytest.mark.parametrize("raw", [_double_pointer, _txt, _dname, _mx])  #74 (line in Coconut source)
@_coconut_lazy_annotated  #75 (line in Coconut source)
def test_decoding_real_messages(raw: str) -> None:  #75 (line in Coconut source)
    msg = _right(decode(bytes.fromhex(raw)))  #76 (line in Coconut source)
    again = _right(decode(encode(msg)))  #77 (line in Coconut source)
    assert again == msg, TYPE_CHECKING or _coconut_assert_msg('again == msg', 'again', again, 'msg', msg)  #78 (line in Coconut source)
    assert encode(again) == encode(msg)  #79 (line in Coconut source)



def test_what_is_in_real_messages() -> None:  #82 (line in Coconut source)
    mx = _right(decode(bytes.fromhex(_mx)))  #83 (line in Coconut source)
    assert mx.question == [Question("mew.org.", MX),]  #84 (line in Coconut source)
    assert mx.answer == [  #85 (line in Coconut source)
        ResourceRecord("mew.org.", MX, classIN, 3569, RD_MX(10, "mail.mew.org.")),]  #86 (line in Coconut source)
    # (the server's record of EDNS's settings isn't among the others)
    assert mx.ednsHeader == EDNSheader(EDNS(0, 4096, False, []))  #89 (line in Coconut source)
    assert mx.additional == []  #90 (line in Coconut source)
    aliases = _right(decode(bytes.fromhex(_dname)))  #91 (line in Coconut source)
    assert [(rr.rrname, rr.rrtype) for rr in aliases.answer] == [  #92 (line in Coconut source)
        ("7kanal.co.il.", DNAME),  #93 (line in Coconut source)
        ("www.7kanal.co.il.", CNAME),  #94 (line in Coconut source)
        ("www.israel7.ru.", CNAME),  #95 (line in Coconut source)
        ("israel7.ru.", A),  #96 (line in Coconut source)
        ("israel7.ru.", A)]  #97 (line in Coconut source)
    assert _right(decode(bytes.fromhex(_txt))).answer[0].rdata == RD_TXT(b"nicolas.kvdb")  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_in_real_messages)  #82 (line in Coconut source)


def test_names_that_have_been_there_are_pointers() -> None:  #102 (line in Coconut source)
    rrs = [  #103 (line in Coconut source)
        ResourceRecord("www.example.com.", CNAME, classIN, 1, RD_CNAME("example.com.")),]  #104 (line in Coconut source)
    raw = encode(makeResponse(1, Question("example.com.", A), rrs))  #106 (line in Coconut source)
    assert raw.count(b"\7example\3com\0") == 1  #107 (line in Coconut source)
    assert raw.endswith(b"\3www\xc0\x0c\0\5\0\1\0\0\0\1\0\2\xc0\x0c")  #108 (line in Coconut source)
    assert _right(decode(raw)).answer == rrs  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_that_have_been_there_are_pointers)  #102 (line in Coconut source)


def test_a_mailbox_can_be_written_with_dots() -> None:  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def message(rname: str, qr: DNSMessage=defaultResponse) -> DNSMessage:  #113 (line in Coconut source)
        return _coconut_tail_call_of(qr._replace)(  #114 (line in Coconut source)
            question=[Question("hostmaster.example.com.", A),],  #115 (line in Coconut source)
            authority=[  #116 (line in Coconut source)
                ResourceRecord(  #117 (line in Coconut source)
                    "example.com.",  #118 (line in Coconut source)
                    SOA,  #119 (line in Coconut source)
                    1,  #120 (line in Coconut source)
                    3600,  #121 (line in Coconut source)
                    RD_SOA("ns1.example.com.", rname, 0, 0, 0, 0, 0)),])  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(message, None, lambda: {"str": lambda: str, "DNSMessage": lambda: DNSMessage})  #113 (line in Coconut source)


    raw = encode(message("hostmaster.example.com."))  #127 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        raw.hex()  #129 (line in Coconut source)
        == "0000858000010000000100000a686f73746d6173746572076578616d706c6503636f6d0000010001c0170006000100000e10001c036e7331c017c00c0000000000000000000000000000000000000000")  #130 (line in Coconut source)
    assert decode(raw) == Right(message("hostmaster@example.com."))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_mailbox_can_be_written_with_dots)  #112 (line in Coconut source)


def _with_labels(n: int) -> bytes:  #135 (line in Coconut source)
    return b"\0\0\1\0\0\1\0\0\0\0\0\0" + b"\1a" * n + b"\0\0\1\0\1"  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_labels)  #135 (line in Coconut source)


def test_messages_that_are_wrong() -> None:  #139 (line in Coconut source)
    raw = encode(defaultQuery)  #140 (line in Coconut source)
    assert _is_decode_error(decode(raw + b"\0"))  #141 (line in Coconut source)
    assert _is_decode_error(decode(raw[:-1]))  #142 (line in Coconut source)
    assert all((_is_decode_error(decode(bytes.fromhex(_mx)[:n])) for n in range(45)))  #143 (line in Coconut source)
    assert _right(decode(_with_labels(127))).question[0].qname == "a." * 127  #144 (line in Coconut source)
    assert decode(_with_labels(128)) == Left(DecodeError("domain name too long"))  #145 (line in Coconut source)
    # pointers have to go back
    start = b"\0\0\1\0\0\1\0\0\0\0\0\0"  #147 (line in Coconut source)
    assert decode(start + b"\xc0\x0c\0\1\0\1") == Left(  #148 (line in Coconut source)
        DecodeError("invalid name compression pointer"))  #149 (line in Coconut source)
    assert _is_decode_error(decode(start + b"\1a\xc0\x0c\0\1\0\1"))  #151 (line in Coconut source)
    assert decode(b"\0\0\x7f\0" + b"\0" * 8) == Left(  #152 (line in Coconut source)
        DecodeError("Unsupported header opcode: 15"))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_that_are_wrong)  #139 (line in Coconut source)


def test_junk_is_never_anything_worse() -> None:  #157 (line in Coconut source)
    rng = Random(3)  #158 (line in Coconut source)
    raws = [bytes.fromhex(raw) for raw in (_double_pointer, _txt, _dname, _mx)]  #159 (line in Coconut source)

    def damaged(raw: bytes) -> bytes:  #161 (line in Coconut source)
        _coconut_where_i_0 = rng.randrange(len(raw))  #163 (line in Coconut source)

        return raw[:_coconut_where_i_0] + bytes([rng.randrange(256),]) + raw[_coconut_where_i_0 + 1:]  #162 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(damaged, None, lambda: {"bytes": lambda: bytes})  #161 (line in Coconut source)


    results = [decode(damaged(damaged(raw))) for raw in raws for _ in range(150)]  #165 (line in Coconut source)
    assert all(((isinstance)(r, Right) or _is_decode_error(r) for r in results))  #166 (line in Coconut source)
    assert all(  #167 (line in Coconut source)
        ((isinstance)(decode(rng.randbytes(40)), (Left, Right)) for _ in range(300)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_junk_is_never_anything_worse)  #157 (line in Coconut source)


def test_several_messages() -> None:  #172 (line in Coconut source)
    raws = [bytes.fromhex(raw) for raw in (_txt, _mx)]  #173 (line in Coconut source)
    stream = b"".join(map(encodeVC, raws))  #174 (line in Coconut source)
    assert decodeMany(stream) == Right((list(map(_right, map(decode, raws))), b""))  #175 (line in Coconut source)
    messages, rest = _right(decodeMany(stream[:-1]))  #176 (line in Coconut source)
    assert (len(messages), rest) == (1, encodeVC(raws[1])[:-1])  #177 (line in Coconut source)
    assert decodeMany(b"\0") == Right(([], b"\0"))  #178 (line in Coconut source)
    assert _is_decode_error(decodeMany(encodeVC(b"junk")))  #179 (line in Coconut source)


# Round trips:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_messages)  #172 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _bytes(rng: Random, most: int=20) -> bytes:  #185 (line in Coconut source)
    return _coconut_tail_call_of(bytes)(  #185 (line in Coconut source)
        (rng.randrange(256) for _ in range(rng.randrange(most))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #185 (line in Coconut source)


def _domain(rng: Random) -> str:  #190 (line in Coconut source)
    return rng.choice(  #190 (line in Coconut source)
        ["", "a", "a.b", "abc", "a.b.c", "a\\.b.c", "\\001.a.b", "\\$.a.b"]  #191 (line in Coconut source)
        ) + "."  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_domain)  #190 (line in Coconut source)


def _mailbox(rng: Random) -> str:  #195 (line in Coconut source)
    return rng.choice(  #195 (line in Coconut source)
        ["", "a", "a@b", "abc", "a@b.c", "first.last@example.org"]  #196 (line in Coconut source)
        ) + "."  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mailbox)  #195 (line in Coconut source)


def _types(rng: Random) -> T.List[TYPE]:  #200 (line in Coconut source)
    return [TYPE(n) for n in sorted({rng.randrange(1, 1025) for _ in range(rng.randrange(15))})]  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types)  #200 (line in Coconut source)


def _rdata(rng: Random) -> T.List[(_coconut.typing.Tuple[TYPE, RData])]:  #205 (line in Coconut source)
    _coconut_where_byte_0 = lambda: rng.getrandbits(8)  #249 (line in Coconut source)
    _coconut_where_half_0 = lambda: rng.getrandbits(16)  #250 (line in Coconut source)
    _coconut_where_word_0 = lambda: rng.getrandbits(32)  #251 (line in Coconut source)


    return [  #206 (line in Coconut source)
        (A, RD_A(IPv4(_coconut_where_word_0()))),  #207 (line in Coconut source)
        (AAAA, RD_AAAA(IPv6(rng.getrandbits(128)))),  #208 (line in Coconut source)
        (NS, RD_NS(_domain(rng))),  #209 (line in Coconut source)
        (CNAME, RD_CNAME(_domain(rng))),  #210 (line in Coconut source)
        (DNAME, RD_DNAME(_domain(rng))),  #211 (line in Coconut source)
        (PTR, RD_PTR(_domain(rng))),  #212 (line in Coconut source)
        (MX, RD_MX(_coconut_where_half_0(), _domain(rng))),  #213 (line in Coconut source)
        (TXT, RD_TXT(rng.randbytes(rng.choice([0, 1, 63, 255, 256, 511, 1024])))),  #214 (line in Coconut source)
        (RP, RD_RP(_mailbox(rng), _domain(rng))), (  #215 (line in Coconut source)
            SOA,  #217 (line in Coconut source)
            RD_SOA(_domain(rng), _mailbox(rng), _coconut_where_word_0(), _coconut_where_word_0(), _coconut_where_word_0(), _coconut_where_word_0(), _coconut_where_word_0())),  #218 (line in Coconut source)
        (SRV, RD_SRV(_coconut_where_half_0(), _coconut_where_half_0(), _coconut_where_half_0(), _domain(rng))),  #220 (line in Coconut source)
        (DS, RD_DS(_coconut_where_half_0(), _coconut_where_byte_0(), _coconut_where_byte_0(), _bytes(rng))),  #221 (line in Coconut source)
        (CDS, RD_CDS(_coconut_where_half_0(), _coconut_where_byte_0(), _coconut_where_byte_0(), _bytes(rng))),  #222 (line in Coconut source)
        (DNSKEY, RD_DNSKEY(_coconut_where_half_0(), _coconut_where_byte_0(), _coconut_where_byte_0(), _bytes(rng))),  #223 (line in Coconut source)
        (CDNSKEY, RD_CDNSKEY(_coconut_where_half_0(), _coconut_where_byte_0(), _coconut_where_byte_0(), _bytes(rng))),  #224 (line in Coconut source)
        (TLSA, RD_TLSA(_coconut_where_byte_0(), _coconut_where_byte_0(), _coconut_where_byte_0(), _bytes(rng))),  #225 (line in Coconut source)
        (NSEC, RD_NSEC(_domain(rng), _types(rng))),  #226 (line in Coconut source)
        (NSEC3, RD_NSEC3(1, 0, _coconut_where_half_0(), _bytes(rng), rng.randbytes(32), _types(rng))),  #227 (line in Coconut source)
        (NSEC3PARAM, RD_NSEC3PARAM(1, 0, _coconut_where_half_0(), _bytes(rng))),  #228 (line in Coconut source)
        (CAA, RD_CAA(_coconut_where_byte_0(), mk(b"issue"), _bytes(rng))),  #229 (line in Coconut source)
        (NULL, RD_NULL(_bytes(rng))),  #230 (line in Coconut source)
        (TYPE(65000), UnknownRData(_bytes(rng))), (  #231 (line in Coconut source)
            RRSIG,  #233 (line in Coconut source)
            RD_RRSIG(  #234 (line in Coconut source)
                RDREP_RRSIG(  #235 (line in Coconut source)
                    A,  #236 (line in Coconut source)
                    8,  #237 (line in Coconut source)
                    2,  #238 (line in Coconut source)
                    _coconut_where_word_0(),  #239 (line in Coconut source)
                    1800000000,  #240 (line in Coconut source)
                    1700000000,  #241 (line in Coconut source)
                    _coconut_where_half_0(),  #242 (line in Coconut source)
                    _domain(rng),  #243 (line in Coconut source)
                    _bytes(rng))))]  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rdata)  #205 (line in Coconut source)


def _records(rng: Random) -> T.List[ResourceRecord]:  #254 (line in Coconut source)
    return [ResourceRecord(_domain(rng), tp, classIN, rng.getrandbits(32), rd)  #255 (line in Coconut source)
        for tp, rd in _rdata(rng)]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_records)  #254 (line in Coconut source)


def test_records_come_back() -> None:  #260 (line in Coconut source)
    rrs = [rr for i in range(20) for rr in _records(Random(i))]  #261 (line in Coconut source)
    assert [_right(decodeResourceRecord(encodeResourceRecord(rr))) for rr in rrs] == rrs  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_records_come_back)  #260 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _flags(rng: Random) -> DNSFlags:  #265 (line in Coconut source)
    _coconut_where_coin_0 = lambda: rng.random() < 0.5  #276 (line in Coconut source)


    return _coconut_tail_call_of(DNSFlags)(  #265 (line in Coconut source)
        rng.choice([QR_Query(), QR_Response()]),  #266 (line in Coconut source)
        rng.choice([OP_STD(), OP_INV(), OP_SSR(), OP_NOTIFY(), OP_UPDATE()]), _coconut_where_coin_0(), _coconut_where_coin_0(), _coconut_where_coin_0(),  #267 (line in Coconut source)
        _coconut_where_coin_0(),  #271 (line in Coconut source)
        RCODE(rng.randrange(16)), _coconut_where_coin_0(), _coconut_where_coin_0())  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flags)  #265 (line in Coconut source)


def test_headers_come_back() -> None:  #279 (line in Coconut source)
    flags = [_flags(Random(i)) for i in range(200)]  #280 (line in Coconut source)
    assert [_right(decodeDNSFlags(encodeDNSFlags(f))) for f in flags] == flags  #281 (line in Coconut source)
    headers = [DNSHeader(i * 300, f) for i, f in enumerate(flags)]  #282 (line in Coconut source)
    assert [_right(decodeDNSHeader(encodeDNSHeader(h))) for h in headers] == headers  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_come_back)  #279 (line in Coconut source)


def test_names_come_back() -> None:  #286 (line in Coconut source)
    doms = [_domain(Random(i)) for i in range(60)]  #287 (line in Coconut source)
    assert [_right(decodeDomain(encodeDomain(dom))) for dom in doms] == doms  #288 (line in Coconut source)
    boxes = [_mailbox(Random(i)) for i in range(60)]  #289 (line in Coconut source)
    assert [_right(decodeMailbox(encodeMailbox(box))) for box in boxes] == boxes  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_come_back)  #286 (line in Coconut source)


def _options(rng: Random) -> T.List[OData]:  #293 (line in Coconut source)
    return [OD_NSID(_bytes(rng)),  #294 (line in Coconut source)
        OD_DAU([8, 13]),  #295 (line in Coconut source)
        OD_DHU([1, 2]),  #296 (line in Coconut source)
        OD_N3U([]),  #297 (line in Coconut source)
        UnknownOData(65001, _bytes(rng)),  #298 (line in Coconut source)
        OD_ClientSubnet(20, 0, makeAddrRange(IPv4(rng.getrandbits(32)), 20).addr),  #299 (line in Coconut source)
        OD_ClientSubnet(56, 48, makeAddrRange(IPv6(rng.getrandbits(128)), 56).addr),  #300 (line in Coconut source)
        # too few bytes, bits after the mask, and a family that there isn't
        OD_ECSgeneric(1, 24, 0, b"\1\2"),  #302 (line in Coconut source)
        OD_ECSgeneric(1, 20, 0, b"\1\2\xff"),  #303 (line in Coconut source)
        OD_ECSgeneric(3, 8, 0, b"\1"),  #304 (line in Coconut source)
        OD_ECSgeneric(1, 40, 0, b"\1\2\3\4\5")]  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #293 (line in Coconut source)


def test_messages_come_back() -> None:  #309 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def message(i: int) -> DNSMessage:  #310 (line in Coconut source)
        rng = Random(i)  #311 (line in Coconut source)
        rrs = _records(rng)  #312 (line in Coconut source)
        return _coconut_tail_call_of(DNSMessage)(  #313 (line in Coconut source)
            DNSHeader(i, _flags(rng)),  #314 (line in Coconut source)
            NoEDNS()  #315 (line in Coconut source)
            if i % 3 == 0  #316 (line in Coconut source)
            else EDNSheader(EDNS(0, 1232 + i, i % 2 == 0, _options(rng))),  #317 (line in Coconut source)
            [Question(_domain(rng), A),],  #318 (line in Coconut source)
            rrs[:5],  #319 (line in Coconut source)
            rrs[5:9],  #320 (line in Coconut source)
            rrs[9:])  #321 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(message, None, lambda: {"int": lambda: int, "DNSMessage": lambda: DNSMessage})  #310 (line in Coconut source)


    messages = list(map(message, range(30)))  #324 (line in Coconut source)
    assert [_right(decode(encode(msg))) for msg in messages] == messages  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_come_back)  #309 (line in Coconut source)


def test_edns() -> None:  #328 (line in Coconut source)
    def there_and_back(rcode: RCODE, eh: AnyEDNSheader) -> (_coconut.typing.Tuple[RCODE, AnyEDNSheader]):  #329 (line in Coconut source)
        got = _right(  #330 (line in Coconut source)
            decode(encode(DNSMessage(DNSHeader(0, DNSFlags(rcode=rcode)), eh))))  #331 (line in Coconut source)
        return (got.header.flags.rcode, got.ednsHeader)  #333 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(there_and_back, None, lambda: {"RCODE": lambda: RCODE, "AnyEDNSheader": lambda: AnyEDNSheader, "_coconut": lambda: _coconut})  #329 (line in Coconut source)


    eh = EDNSheader(EDNS(0, 1232, True, []))  #335 (line in Coconut source)
    # more than fits into the header
    assert there_and_back(BadVers, eh) == (BadVers, eh)  #337 (line in Coconut source)
    assert there_and_back(RCODE(0xfff), eh) == (RCODE(0xfff), eh)  #338 (line in Coconut source)
    assert there_and_back(BadVers, NoEDNS()) == (FormatErr, NoEDNS())  #339 (line in Coconut source)
    # a size that makes no sense is the nearest one that does
    assert there_and_back(NoErr, EDNSheader(EDNS(0, 1, False, [])))[1] == EDNSheader(  #341 (line in Coconut source)
        EDNS(0, minUdpSize, False, []))  #342 (line in Coconut source)
    # two of them aren't allowed
    opt = ResourceRecord(".", OPT, 1232, 0, RD_OPT([]))  #345 (line in Coconut source)
    twice = _right(decode(encode(DNSMessage(additional=[opt, opt]))))  #346 (line in Coconut source)
    assert twice.ednsHeader == InvalidEDNS()  #347 (line in Coconut source)
    assert twice.additional == [opt, opt]  #348 (line in Coconut source)
    assert fromDNSMessage(twice, ((lambda _coconut_obj: _coconut_obj.answer) if TYPE_CHECKING else _coconut.operator.attrgetter("answer"))) == Left(DecodeError("Malformed EDNS message"))  #349 (line in Coconut source)
    assert (ifEDNS(eh, 1, 2), ifEDNS(NoEDNS(), 1, 2)) == (1, 2)  #350 (line in Coconut source)
    assert mapEDNS(eh, ((lambda _coconut_obj: _coconut_obj.ednsUdpSize) if TYPE_CHECKING else _coconut.operator.attrgetter("ednsUdpSize")), 0) == 1232  #351 (line in Coconut source)
    assert mapEDNS(NoEDNS(), ((lambda _coconut_obj: _coconut_obj.ednsUdpSize) if TYPE_CHECKING else _coconut.operator.attrgetter("ednsUdpSize")), 0) == 0  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_edns)  #328 (line in Coconut source)


def test_times() -> None:  #355 (line in Coconut source)
    assert dnsTime(1000, 900) == 1000  #356 (line in Coconut source)
    assert dnsTime(900, 1000) == 900  #357 (line in Coconut source)
    # around when 32 bits run out, in 2106
    end = 2**32  #359 (line in Coconut source)
    assert dnsTime(5, end - 5) == end + 5  #360 (line in Coconut source)
    assert dnsTime(end - 5, end + 5) == end - 5  #361 (line in Coconut source)
    rr = ResourceRecord(  #362 (line in Coconut source)
        "a.",  #363 (line in Coconut source)
        RRSIG,  #364 (line in Coconut source)
        classIN,  #365 (line in Coconut source)
        0,  #366 (line in Coconut source)
        RD_RRSIG(RDREP_RRSIG(A, 8, 1, 0, end + 5, end - 5, 1, "a.", b"")))  #367 (line in Coconut source)
    assert decodeResourceRecordAt(end, encodeResourceRecord(rr)) == Right(rr)  #369 (line in Coconut source)
    assert show(rr.rdata) == "A 8 1 0 21060207062821 21060207062811 1 a. "  #370 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #355 (line in Coconut source)


def test_taking_names_apart() -> None:  #376 (line in Coconut source)
    assert splitDomain("www.example.com") == Right((b"www", "example.com"))  #377 (line in Coconut source)
    assert splitDomain("com") == Right((b"com", ""))  #378 (line in Coconut source)
    assert splitDomain("com.") == Right((b"com", ""))  #379 (line in Coconut source)
    assert splitDomain("a\\.b\\001\\\\c.d") == Right((b"a.b\1\\c", "d"))  #380 (line in Coconut source)
    assert splitDomain("\\255.d") == Right((b"\xff", "d"))  #381 (line in Coconut source)
    assert splitMailbox("first.last@example.org") == Right(  #382 (line in Coconut source)
        (b"first.last", "example.org"))  #383 (line in Coconut source)
    assert splitMailbox("hostmaster.example.org") == Right(  #385 (line in Coconut source)
        (b"hostmaster.example.org", ""))  #386 (line in Coconut source)
    wrong = ["..", ".a", "a\\", "\\256.a", "\\2.a"]  #388 (line in Coconut source)
    assert [_is_decode_error(splitDomain(dom)) for dom in wrong] == [True,] * 5  #389 (line in Coconut source)
    assert normalize("Example.COM") == normalize("example.com.") == "example.com."  #390 (line in Coconut source)
    assert (normalizeCase("A."), normalizeRoot("A")) == ("a.", "A.")  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking_names_apart)  #376 (line in Coconut source)


def test_names_that_cannot_be_written() -> None:  #394 (line in Coconut source)
    assert (isinstance)(raised(lambda: encodeDomain("a..b")), DecodeError)  #395 (line in Coconut source)
    assert raised(lambda: encodeDomain("a" * 64 + ".b")) == IllegalDomain()  #396 (line in Coconut source)


# Showing, as in zones' files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_that_cannot_be_written)  #394 (line in Coconut source)


def test_showing() -> None:  #402 (line in Coconut source)
    shown = {  #403 (line in Coconut source)
        RD_A(toIPv4([192, 0, 2, 1])): "192.0.2.1",  #404 (line in Coconut source)
        RD_MX(10, "mail.a."): "10 mail.a.",  #405 (line in Coconut source)
        RD_SOA("a.", "b@a.", 1, 2, 3, 4, 5): "a. b@a. 1 2 3 4 5",  #406 (line in Coconut source)
        RD_TXT(b'say "hi"\\\n\xff'): '"say \\"hi\\"\\\\\\010\\255"',  #407 (line in Coconut source)
        RD_SRV(1, 2, 3, "a."): "1 2 3 a.",  #408 (line in Coconut source)
        RD_DS(1, 2, 3, b"\xab\xcd"): "1 2 3 abcd",  #409 (line in Coconut source)
        RD_DNSKEY(256, 3, 8, b"key"): "256 3 8 a2V5",  #410 (line in Coconut source)
        RD_NSEC3PARAM(1, 0, 5, b""): "1 0 5 -",  #411 (line in Coconut source)
        RD_NULL(b"\1\2"): "\\# 2 0102",  #412 (line in Coconut source)
        RD_CAA(0, mk(b"issue"), b"ca"): '0 issue "ca"'}  #413 (line in Coconut source)
    assert [show(rd) for rd in shown] == list(shown.values())  #415 (line in Coconut source)
    assert show(RD_NSEC("b.", [A, TYPE(1234)])) == "b. A TYPE1234"  #416 (line in Coconut source)
    assert show(RD_NSEC3(1, 0, 5, b"\xab", b"foobar", [NS,])) == "1 0 5 ab CPNMUOJ1E8 NS"  #417 (line in Coconut source)
    assert (show(A), show(NameErr), show(RCODE(99))) == ("A", "NXDomain", "RCODE 99")  #418 (line in Coconut source)
    assert (show(NSID), show(OptCode(99))) == ("NSID", "OptCode99")  #419 (line in Coconut source)
    assert show(OD_NSID(b"ns\1")) == "NSID 6e7301;ns?"  #420 (line in Coconut source)
    assert show(OD_DAU([8, 13])) == "DAU 8,13"  #421 (line in Coconut source)
    assert show(OD_ClientSubnet(24, 0, toIPv4([1, 2, 3, 0]))) == "1 24 0 1.2.3.0"  #422 (line in Coconut source)


# Questions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing)  #402 (line in Coconut source)


def test_query_controls() -> None:  #428 (line in Coconut source)
    ctls = (  #429 (line in Coconut source)
        ((((rdFlag(FlagClear()))  #430 (line in Coconut source)
        .__mappend__(adFlag(FlagSet())))  #431 (line in Coconut source)
        .__mappend__(rdFlag(FlagSet())))  #432 (line in Coconut source)
        .__mappend__(ednsSetVersion(Just(1))))  #433 (line in Coconut source)
        .__mappend__(  #434 (line in Coconut source)
            ednsSetOptions(ODataAdd([OD_NSID(b""), OD_DAU([8,]), OD_NSID(b"x")]))))  #435 (line in Coconut source)
    assert show(ctls) == "rd:0,ad:1,edns.version:1,edns.options:[NSID,DAU]"  #438 (line in Coconut source)
    assert show(QueryControls()) == ""  #439 (line in Coconut source)
    msg = makeQuery(7, Question("a.", A), ctls)  #440 (line in Coconut source)
    assert msg.header == DNSHeader(7, DNSFlags(recDesired=False, authenData=True))  #441 (line in Coconut source)
    assert msg.ednsHeader == EDNSheader(  #442 (line in Coconut source)
        EDNS(1, 1232, False, [OD_NSID(b""), OD_DAU([8,])]))  #443 (line in Coconut source)
    assert makeEmptyQuery(QueryControls()) == defaultQuery  #445 (line in Coconut source)
    assert makeEmptyQuery(ednsEnabled(FlagClear())).ednsHeader == NoEDNS()  #446 (line in Coconut source)
    # a reset goes before what comes after it, and leaves the default
    reset = doFlag(FlagReset()).__mappend__(doFlag(FlagSet()))  #448 (line in Coconut source)
    assert makeEmptyQuery(reset) == defaultQuery  #449 (line in Coconut source)
    assert ODataAdd([OD_NSID(b""),]).__mappend__(ODataSet([OD_DAU([]),])) == ODataSet(  #450 (line in Coconut source)
        [OD_NSID(b""), OD_DAU([])])  #451 (line in Coconut source)
    assert ODataSet([]).__mappend__(ODataAdd([OD_DAU([]),])) == ODataSet([])  #453 (line in Coconut source)


# A server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_query_controls)  #428 (line in Coconut source)


_localhost = tupleToHostAddress((127, 0, 0, 1))  #459 (line in Coconut source)

_soa_record = ResourceRecord(  #461 (line in Coconut source)
    "example.com.",  #462 (line in Coconut source)
    SOA,  #463 (line in Coconut source)
    classIN,  #464 (line in Coconut source)
    60,  #465 (line in Coconut source)
    RD_SOA("ns.example.com.", "me@example.com.", 1, 2, 3, 4, 5))  #466 (line in Coconut source)

_zone: T.Dict[(_coconut.typing.Tuple[str, TYPE]), T.List[RData]] = {  #469 (line in Coconut source)
    ("www.example.com.", A): [RD_A(toIPv4([192, 0, 2, i])) for i in (1, 2)],  #470 (line in Coconut source)
    ("www.example.com.", AAAA): [RD_AAAA(toIPv6([1, 2, 3, 4, 5, 6, 7, 8])),],  #471 (line in Coconut source)
    ("example.com.", MX): [RD_MX(10, "www.example.com."), RD_MX(20, "big.example.com.")],  #472 (line in Coconut source)
    ("example.com.", NS): [RD_NS("ns.example.com."),],  #473 (line in Coconut source)
    ("example.com.", TXT): [RD_TXT(b"hello"),],  #474 (line in Coconut source)
    ("example.com.", SOA): [_soa_record.rdata,],  #475 (line in Coconut source)
    ("1.2.0.192.in-addr.arpa.", PTR): [RD_PTR("www.example.com."),],  #476 (line in Coconut source)
    (f"{'8.0.0.0.7.0.0.0.6.0.0.0.5.0.0.0.4.0.0.0.3.0.0.0.2.0.0.0.1.0.0.0'}.ip6.arpa.", PTR): [  #477 (line in Coconut source)
        RD_PTR("www.example.com."),],  #478 (line in Coconut source)
    ("_sip._tcp.example.com.", SRV): [RD_SRV(0, 5, 5060, "www.example.com."),],  #480 (line in Coconut source)
    ("big.example.com.", A): [RD_A(IPv4(n)) for n in range(100)]}  #481 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _answer(msg: DNSMessage) -> DNSMessage:  #485 (line in Coconut source)
    """What the zone's server says."""  #486 (line in Coconut source)
    q = msg.question[0]  #487 (line in Coconut source)
    there = any((name == q.qname for name, _ in _zone))  #488 (line in Coconut source)
    return _coconut_tail_call_of(makeResponse(  #489 (line in Coconut source)
        msg.header.identifier,  #490 (line in Coconut source)
        q, [  #491 (line in Coconut source)
            ResourceRecord(q.qname, q.qtype, classIN, 60, rd)  #493 (line in Coconut source)
            for rd in _zone.get((q.qname, q.qtype), [])]  #494 (line in Coconut source)
        )._replace)(  #496 (line in Coconut source)
        header=DNSHeader(  #497 (line in Coconut source)
            msg.header.identifier,  #498 (line in Coconut source)
            DNSFlags(QR_Response(), rcode=NoErr if there else NameErr)),  #499 (line in Coconut source)
        authority=[_soa_record,])  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #485 (line in Coconut source)


def _is_too_big(msg: DNSMessage) -> bool:  #505 (line in Coconut source)
    return len(encode(msg)) > 1232  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_too_big)  #505 (line in Coconut source)


@do  #508 (line in Coconut source)
@_coconut_lazy_annotated  #509 (line in Coconut source)
async def _serve_udp(  #509 (line in Coconut source)
    sock: Socket,  #510 (line in Coconut source)
    asked: IORef[T.List[DNSMessage]],  #511 (line in Coconut source)
    respond: _coconut.typing.Callable[[DNSMessage], T.List[bytes]]  #512 (line in Coconut source)
    ) -> IO[T.Any]:  #513 (line in Coconut source)
    msg, client = await receiveFrom(sock)  #514 (line in Coconut source)
    await modifyIORef(asked, lambda seen: seen + [msg,])  #515 (line in Coconut source)
    await mapM_(lambda raw: sendTo(sock, raw, client), respond(msg))  #516 (line in Coconut source)
    return _serve_udp(sock, asked, respond)  #517 (line in Coconut source)



@do  #520 (line in Coconut source)
@_coconut_lazy_annotated  #521 (line in Coconut source)
async def _serve_tcp(sock: Socket) -> IO[T.Any]:  #521 (line in Coconut source)
    conn, _ = await accept(sock)  #522 (line in Coconut source)
    msg = await receiveVC(conn)  #523 (line in Coconut source)
    await sendVC(conn, encode(_answer(msg)))  #524 (line in Coconut source)
    await close(conn)  #525 (line in Coconut source)
    return _serve_tcp(sock)  #526 (line in Coconut source)



def _honest(msg: DNSMessage) -> T.List[bytes]:  #529 (line in Coconut source)
    _coconut_where_answer_0 = _answer(msg)  #541 (line in Coconut source)


    return [encode(  #530 (line in Coconut source)
            _coconut_where_answer_0._replace(  #531 (line in Coconut source)
                header=_coconut_where_answer_0.header._replace(  #532 (line in Coconut source)
                    flags=_coconut_where_answer_0.header.flags._replace(trunCation=True)),  #533 (line in Coconut source)
                answer=[])  #535 (line in Coconut source)
            if _is_too_big(_coconut_where_answer_0) else _coconut_where_answer_0),]  #537 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_honest)  #529 (line in Coconut source)


@do  #544 (line in Coconut source)
@_coconut_lazy_annotated  #545 (line in Coconut source)
async def _open(kind: T.Any, port: int) -> IO[Socket]:  #545 (line in Coconut source)
    sock = await socket(AF_INET, kind, 0)  #546 (line in Coconut source)
    await setSocketOption(sock, ReuseAddr, 1)  #547 (line in Coconut source)
    await bind(sock, SockAddrInet(port, _localhost))  #548 (line in Coconut source)
    return IO.__pure__(sock)  #549 (line in Coconut source)



_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #552 (line in Coconut source)

@_coconut_tco  #556 (line in Coconut source)
def _with_server(  #552 (line in Coconut source)
    use: _coconut.typing.Callable[[int, IORef[T.List[DNSMessage]]], IO[_coconut_typevar_R_0]],  #553 (line in Coconut source)
    respond: _coconut.typing.Callable[[DNSMessage], T.List[bytes]]=_honest) -> _coconut_typevar_R_0:  #554 (line in Coconut source)
    """use, with the port of a server, and what it has been asked."""  #556 (line in Coconut source)

    @do  #558 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut_typevar_R_0": lambda: not TYPE_CHECKING and _coconut_typevar_R_0})  #559 (line in Coconut source)
    async def with_udp(udp: Socket) -> IO[_coconut_typevar_R_0]:  #559 (line in Coconut source)
        address: T.Any = await getSocketName(udp)  #560 (line in Coconut source)
        asked = await newIORef(T.cast(T.List[DNSMessage], []))  #561 (line in Coconut source)
        return withAsync(  #562 (line in Coconut source)
            _serve_udp(udp, asked, respond),  #563 (line in Coconut source)
            lambda _: bracket(  #564 (line in Coconut source)
                _open(Stream, address.port),  #565 (line in Coconut source)
                close,  #566 (line in Coconut source)
                lambda tcp: listen(tcp, 5).__bind__(  #567 (line in Coconut source)
                    lambda _: withAsync(_serve_tcp(tcp), lambda _: use(address.port, asked)))))  #568 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(bracket(_open(Datagram, 0), close, with_udp))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_server)  #552 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _conf(port: int) -> ResolvConf:  #576 (line in Coconut source)
    return _coconut_tail_call_of(defaultResolvConf._replace)(  #576 (line in Coconut source)
        resolvInfo=RCHostPort("127.0.0.1", port))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conf)  #576 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #581 (line in Coconut source)

@_coconut_tco  #586 (line in Coconut source)
def _with_resolver(  #581 (line in Coconut source)
    use: _coconut.typing.Callable[[Resolver], IO[_coconut_typevar_R_1]],  #582 (line in Coconut source)
    respond: _coconut.typing.Callable[[DNSMessage], T.List[bytes]]=_honest,  #583 (line in Coconut source)
    change: _coconut.typing.Callable[[ResolvConf], ResolvConf]=ident) -> (_coconut.typing.Tuple[_coconut_typevar_R_1,  #584 (line in Coconut source)
    T.List[DNSMessage]]):  #585 (line in Coconut source)
    @do  #586 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and  #587 (line in Coconut source)
        int, "IORef": lambda: not TYPE_CHECKING and  #588 (line in Coconut source)
        IORef, "T": lambda: not TYPE_CHECKING and T, "DNSMessage": lambda: not TYPE_CHECKING and DNSMessage, "IO": lambda: not TYPE_CHECKING and  #589 (line in Coconut source)
        IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "_coconut_typevar_R_1": lambda: not TYPE_CHECKING and _coconut_typevar_R_1})  #590 (line in Coconut source)
    async def ask(  #587 (line in Coconut source)
        port: int,  #588 (line in Coconut source)
        asked: IORef[T.List[DNSMessage]]  #589 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_R_1, T.List[DNSMessage]])]:  #590 (line in Coconut source)
        seed = await makeResolvSeed(change(_conf(port)))  #591 (line in Coconut source)
        result = await withResolver(seed, use)  #592 (line in Coconut source)
        return readIORef(asked).__fmap__(lambda seen: (result, seen))  #593 (line in Coconut source)


    return _coconut_tail_call_of(_with_server)(ask, respond)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_resolver)  #581 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #598 (line in Coconut source)

def _looked_up(use: _coconut.typing.Callable[[Resolver], IO[_coconut_typevar_R_2]]) -> _coconut_typevar_R_2:  #598 (line in Coconut source)
    return _with_resolver(use)[0]  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #598 (line in Coconut source)


def test_looking_up_addresses() -> None:  #601 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupA, {1: "www.example.com"}, 2, ())) == Right(  #602 (line in Coconut source)
        [toIPv4([192, 0, 2, 1]), toIPv4([192, 0, 2, 2])])  #603 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupAAAA, {1: "www.example.com."}, 2, ())) == Right(  #605 (line in Coconut source)
        [toIPv6([1, 2, 3, 4, 5, 6, 7, 8]),])  #606 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupA, {1: "example.com"}, 2, ())) == Right([])  #608 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupA, {1: "elsewhere.com"}, 2, ())) == Left(NameError_())  #609 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupAviaMX, {1: "www.example.com"}, 2, ())) == Right([])  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking_up_addresses)  #601 (line in Coconut source)


def test_looking_up_everything_else() -> None:  #613 (line in Coconut source)
    @do  #614 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Resolver": lambda: not TYPE_CHECKING and Resolver, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #615 (line in Coconut source)
    async def everything(resolver: Resolver) -> IO[T.List[T.Any]]:  #615 (line in Coconut source)
        mx = await lookupMX(resolver, "example.com")  #616 (line in Coconut source)
        ns = await lookupNS(resolver, "example.com")  #617 (line in Coconut source)
        auth = await lookupNSAuth(resolver, "example.com")  #618 (line in Coconut source)
        txt = await lookupTXT(resolver, "example.com")  #619 (line in Coconut source)
        soa = await lookupSOA(resolver, "example.com")  #620 (line in Coconut source)
        names = await lookupRDNS(resolver, "192.0.2.1")  #621 (line in Coconut source)
        names6 = await lookupRDNS(resolver, "1:2:3:4:5:6:7:8")  #622 (line in Coconut source)
        srv = await lookupSRV(resolver, "_sip._tcp.example.com")  #623 (line in Coconut source)
        mail = await lookupAviaMX(resolver, "example.com")  #624 (line in Coconut source)
        mail6 = await lookupAAAAviaMX(resolver, "example.com")  #625 (line in Coconut source)
        return IO.__pure__(  #626 (line in Coconut source)
            [mx, ns, auth, txt, soa, names, names6, srv, mail.__fmap__(len), mail6])  #627 (line in Coconut source)


    assert _looked_up(everything) == [  #630 (line in Coconut source)
        Right([("www.example.com.", 10), ("big.example.com.", 20)]),  #631 (line in Coconut source)
        Right(["ns.example.com.",]),  #632 (line in Coconut source)
        Right([]),  #633 (line in Coconut source)
        Right([b"hello",]),  #634 (line in Coconut source)
        Right([("ns.example.com.", "me@example.com.", 1, 2, 3, 4, 5),]),  #635 (line in Coconut source)
        Right(["www.example.com.",]),  #636 (line in Coconut source)
        Right(["www.example.com.",]),  #637 (line in Coconut source)
        Right([(0, 5, 5060, "www.example.com."),]),  #638 (line in Coconut source)
        Right(102),  #639 (line in Coconut source)
        Right([toIPv6([1, 2, 3, 4, 5, 6, 7, 8]),])]  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking_up_everything_else)  #613 (line in Coconut source)


def test_an_answer_that_only_fits_over_tcp() -> None:  #644 (line in Coconut source)
    assert _looked_up(_coconut_complex_partial(lookupA, {1: "big.example.com"}, 2, ())) == Right(  #645 (line in Coconut source)
        list(map(IPv4, range(100))))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_answer_that_only_fits_over_tcp)  #644 (line in Coconut source)


def test_names_that_nobody_is_asked_about() -> None:  #650 (line in Coconut source)
    names = ["", "localhost", "a:b.c", "a/b.c", "a" * 64 + ".com", "a." * 200]  #651 (line in Coconut source)
    results, asked = _with_resolver(  #652 (line in Coconut source)
        lambda resolver: mapM(lambda dom: lookupA(resolver, dom), names))  #653 (line in Coconut source)
    assert results == [Left(IllegalDomain()),] * 6  #655 (line in Coconut source)
    axfr = _looked_up(_coconut_complex_partial(lookupRaw, {1: "example.com", 2: AXFR}, 3, ()))  #656 (line in Coconut source)
    assert axfr == Left(InvalidAXFRLookup())  #657 (line in Coconut source)
    assert asked == []  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_that_nobody_is_asked_about)  #650 (line in Coconut source)


def test_servers_that_do_not_know_edns() -> None:  #661 (line in Coconut source)
    @_coconut_tco  #662 (line in Coconut source)
    def respond(msg: DNSMessage) -> T.List[bytes]:  #662 (line in Coconut source)
        if msg.ednsHeader == NoEDNS():  #663 (line in Coconut source)
            return _coconut_tail_call_of(_honest)(msg)  #663 (line in Coconut source)
        return [  #663 (line in Coconut source)
            encode(  #664 (line in Coconut source)
                DNSMessage(  #665 (line in Coconut source)
                    DNSHeader(  #666 (line in Coconut source)
                        msg.header.identifier, DNSFlags(QR_Response(), rcode=FormatErr)))),]  #667 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond, None, lambda: {"DNSMessage": lambda: DNSMessage, "T": lambda: T, "bytes": lambda: bytes})  #662 (line in Coconut source)


    result, asked = _with_resolver(_coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()), respond)  #673 (line in Coconut source)
    assert result == Right([b"hello",])  #674 (line in Coconut source)
    assert [msg.ednsHeader == NoEDNS() for msg in asked] == [False, True]  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_servers_that_do_not_know_edns)  #661 (line in Coconut source)


def test_other_answers_are_ignored() -> None:  #678 (line in Coconut source)
    def respond(msg: DNSMessage) -> T.List[bytes]:  #679 (line in Coconut source)
        good = _answer(msg)  #680 (line in Coconut source)
        return [  #681 (line in Coconut source)
            b"junk",  #682 (line in Coconut source)
            encode(  #683 (line in Coconut source)
                good._replace(  #684 (line in Coconut source)
                    header=good.header._replace(identifier=msg.header.identifier ^ 1),  #685 (line in Coconut source)
                    answer=[])),  #686 (line in Coconut source)
            encode(good._replace(question=[Question("elsewhere.com.", TXT),], answer=[])),  #689 (line in Coconut source)
            encode(good)]  #690 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond, None, lambda: {"DNSMessage": lambda: DNSMessage, "T": lambda: T, "bytes": lambda: bytes})  #679 (line in Coconut source)


    assert _with_resolver(_coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()), respond)[0] == Right([b"hello",])  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_answers_are_ignored)  #678 (line in Coconut source)


def test_servers_that_say_nothing() -> None:  #696 (line in Coconut source)
    result, asked = _with_resolver(  #697 (line in Coconut source)
        _coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()),  #698 (line in Coconut source)
        const([]),  #699 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(resolvTimeout=100000, resolvRetry=2)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", resolvTimeout=100000, resolvRetry=2)))  #700 (line in Coconut source)
    assert result == Left(RetryLimitExceeded())  #702 (line in Coconut source)
    assert len(asked) == 2  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_servers_that_say_nothing)  #696 (line in Coconut source)


def test_errors_of_servers() -> None:  #706 (line in Coconut source)
    def failing(rcode: RCODE) -> T.Any:  #707 (line in Coconut source)
        return _with_resolver(  #708 (line in Coconut source)
            _coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()),  #709 (line in Coconut source)
            lambda msg: [  #710 (line in Coconut source)
                encode(  #711 (line in Coconut source)
                    DNSMessage(  #712 (line in Coconut source)
                        DNSHeader(  #713 (line in Coconut source)
                            msg.header.identifier, DNSFlags(QR_Response(), rcode=rcode)),  #714 (line in Coconut source)
                        question=msg.question)),]  #716 (line in Coconut source)
            )[0]  #720 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"RCODE": lambda: RCODE, "T": lambda: T})  #707 (line in Coconut source)


    codes = [ServFail, NotImpl, Refused, YXDomain]  #722 (line in Coconut source)
    assert [failing(rcode) for rcode in codes] == [  #723 (line in Coconut source)
        Left(ServerFailure()),  #724 (line in Coconut source)
        Left(NotImplemented_()),  #725 (line in Coconut source)
        Left(OperationRefused()),  #726 (line in Coconut source)
        Left(UnknownDNSError())]  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_of_servers)  #706 (line in Coconut source)


@pytest.mark.parametrize("concurrently", [False, True])  #731 (line in Coconut source)
@_coconut_lazy_annotated  #732 (line in Coconut source)
def test_several_servers(concurrently: bool) -> None:  #732 (line in Coconut source)
    """One of which can't even be there: nothing answers at that address."""  #733 (line in Coconut source)

    @_coconut_tco  #735 (line in Coconut source)
    def change(conf: T.Any) -> ResolvConf:  #735 (line in Coconut source)
        return _coconut_tail_call_of(conf._replace)(  #735 (line in Coconut source)
            resolvTimeout=300000, resolvRetry=1, resolvConcurrent=concurrently)  #736 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"T": lambda: T, "ResolvConf": lambda: ResolvConf})  #735 (line in Coconut source)


    @do  #739 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #740 (line in Coconut source)
    async def ask(port: int, _: T.Any) -> IO[T.Any]:  #740 (line in Coconut source)
        good = await makeResolvSeed(change(_conf(port)))  #741 (line in Coconut source)
        silent = await _open(Datagram, 0)  #742 (line in Coconut source)
        address: T.Any = await getSocketName(silent)  #743 (line in Coconut source)
        bad = await makeResolvSeed(_conf(address.port))  #744 (line in Coconut source)
        both = good._replace(nameservers=[*bad.nameservers, *good.nameservers])  #745 (line in Coconut source)
        answer = await withResolver(both, _coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()))  #746 (line in Coconut source)
        await close(silent)  #747 (line in Coconut source)
        return IO.__pure__(answer)  #748 (line in Coconut source)


    assert _with_server(ask) == Right([b"hello",])  #750 (line in Coconut source)



def test_a_server_that_is_not_there() -> None:  #753 (line in Coconut source)
    @do  #754 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #755 (line in Coconut source)
    async def ask() -> IO[T.Any]:  #755 (line in Coconut source)
        sock = await _open(Datagram, 0)  #756 (line in Coconut source)
        address: T.Any = await getSocketName(sock)  #757 (line in Coconut source)
        await close(sock)  #758 (line in Coconut source)
        conf = _conf(address.port)._replace(resolvTimeout=200000, resolvRetry=1)  #759 (line in Coconut source)
        seed = await makeResolvSeed(conf)  #760 (line in Coconut source)
        return withResolver(seed, _coconut_complex_partial(lookupTXT, {1: "example.com"}, 2, ()))  #761 (line in Coconut source)


    result = unIO(ask())  #763 (line in Coconut source)
    # (some systems say that nothing is there, and others say nothing)
    assert (isinstance)(result, Left)  #765 (line in Coconut source)
    assert (isinstance)(result.x, (NetworkFailure, RetryLimitExceeded))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_server_that_is_not_there)  #753 (line in Coconut source)


def test_a_cache() -> None:  #769 (line in Coconut source)
    @do  #770 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Resolver": lambda: not TYPE_CHECKING and Resolver, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #771 (line in Coconut source)
    async def ask(resolver: Resolver) -> IO[T.List[T.Any]]:  #771 (line in Coconut source)
        answers = await mapM(  #772 (line in Coconut source)
            lambda _: lookupTXT(resolver, "example.com"), range(3))  #773 (line in Coconut source)
        # that there's nothing is kept too
        missing = await mapM(lambda _: lookupA(resolver, "elsewhere.com"), range(3))  #776 (line in Coconut source)
        nothing_there = await mapM(lambda _: lookupAAAA(resolver, "example.com"), range(3))  #777 (line in Coconut source)
        return IO.__pure__([*answers, *missing, *nothing_there])  #778 (line in Coconut source)


    results, asked = _with_resolver(  #780 (line in Coconut source)
        ask,  #781 (line in Coconut source)
        change=_coconut.operator.methodcaller("_replace", resolvCache=Just(CacheConf(pruningDelay=1, maximumTTL=1))))  #782 (line in Coconut source)
    assert results == (  #784 (line in Coconut source)
        [Right([b"hello",]),] * 3 + [Left(NameError_()),] * 3 + [Right([]),] * 3)  #785 (line in Coconut source)
    assert [msg.question[0].qtype for msg in asked] == [TXT, A, AAAA]  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_cache)  #769 (line in Coconut source)


def test_what_is_in_the_cache() -> None:  #790 (line in Coconut source)
    @do  #791 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #792 (line in Coconut source)
    async def ask() -> IO[T.List[T.Any]]:  #792 (line in Coconut source)
        cache = await newCache(1)  #793 (line in Coconut source)
        await insertCache(("a.", A), 100, Right([]), cache)  #794 (line in Coconut source)
        await insertCache(("b.", A), 0, Left(NameError_()), cache)  #795 (line in Coconut source)
        await insertCache(("c.", A), 100, Right([]), cache)  #796 (line in Coconut source)
        found = await lookupCache(("a.", A), cache)  #797 (line in Coconut source)
        missing = await lookupCache(("a.", MX), cache)  #798 (line in Coconut source)
        update = await cache.reaperRead  #799 (line in Coconut source)
        await cache.reaperKill  #800 (line in Coconut source)
        return IO.__pure__([found.__fmap__(_coconut.operator.itemgetter((1))), missing, len(update.__toList__())])  #801 (line in Coconut source)


    assert unIO(ask()) == [Just(Right([])), nothing, 3]  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_in_the_cache)  #790 (line in Coconut source)


def test_the_controls_of_a_question() -> None:  #806 (line in Coconut source)
    _, asked = _with_resolver(  #807 (line in Coconut source)
        _coconut_complex_partial(lookupRawCtl, {1: "example.com", 2: TXT, 3: adFlag(FlagSet())}, 4, ()),  #808 (line in Coconut source)
        change=  #809 (line in Coconut source)
            _coconut.operator.methodcaller("_replace", resolvQueryControls=adFlag(FlagClear()).__mappend__(doFlag(FlagSet()))))  #810 (line in Coconut source)
    assert asked[0].header.flags.authenData  #813 (line in Coconut source)
    assert asked[0].ednsHeader == EDNSheader(EDNS(ednsDnssecOk=True))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_controls_of_a_question)  #806 (line in Coconut source)


def test_responses() -> None:  #817 (line in Coconut source)
    q = Question("a.", A)  #818 (line in Coconut source)
    assert responseA(1, q, [toIPv4([1, 2, 3, 4]),]).answer == [  #819 (line in Coconut source)
        ResourceRecord("a.", A, classIN, 300, RD_A(toIPv4([1, 2, 3, 4]))),]  #820 (line in Coconut source)
    assert responseAAAA(1, q, [IPv6(1),]).answer[0].rdata == RD_AAAA(IPv6(1))  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #817 (line in Coconut source)


def test_the_systems_servers(tmp_path: T.Any) -> None:  #825 (line in Coconut source)
    path = tmp_path / "resolv.conf"  #826 (line in Coconut source)
    path.write_text(  #827 (line in Coconut source)
        "# comment\nsearch example.com\nnameserver 192.0.2.1\nnameserver\t::1 \n",  #828 (line in Coconut source)
        encoding="utf-8")  #829 (line in Coconut source)
    servers = unIO(getDefaultDnsServers(str(path)))  #831 (line in Coconut source)
    if os.name == "nt":  #832 (line in Coconut source)
        assert all(("." in server or ":" in server for server in servers))  #833 (line in Coconut source)
    else:  #834 (line in Coconut source)
        assert servers == ["192.0.2.1", "::1"]  #835 (line in Coconut source)
        path.write_text("", encoding="utf-8")  #836 (line in Coconut source)
        empty = defaultResolvConf._replace(resolvInfo=RCFilePath(str(path)))  #837 (line in Coconut source)
        assert raised(lambda: unIO(makeResolvSeed(empty))) == BadConfiguration()  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_systems_servers)  #825 (line in Coconut source)


def test_errors() -> None:  #841 (line in Coconut source)
    assert NetworkFailure(OSError(1, "x")) == NetworkFailure(OSError(1, "x"))  #842 (line in Coconut source)
    assert NameError_() != ServerFailure()  #843 (line in Coconut source)
    assert len({NameError_(), NameError_(), DecodeError("a"), DecodeError("b")}) == 3  #844 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #841 (line in Coconut source)
