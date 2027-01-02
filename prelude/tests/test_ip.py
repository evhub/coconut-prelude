#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd30eda92

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_ip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.IP and Data.IP.RouteTable (the iproute package).
"""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from random import Random  #6 (line in Coconut source)

import prelude.Data.IP.RouteTable as Table  #8 (line in Coconut source)
from prelude import enumFrom  #9 (line in Coconut source)
from prelude import enumFromThen  #9 (line in Coconut source)
from prelude import enumFromThenTo  #9 (line in Coconut source)
from prelude import enumFromTo  #9 (line in Coconut source)
from prelude import fromEnum  #9 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import maxBound  #10 (line in Coconut source)
from prelude import minBound  #10 (line in Coconut source)
from prelude import pred  #10 (line in Coconut source)
from prelude import read  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import succ  #10 (line in Coconut source)
from prelude import toEnum  #10 (line in Coconut source)
from prelude import foldl  #11 (line in Coconut source)
from prelude import foldr  #11 (line in Coconut source)
from prelude import toList  #11 (line in Coconut source)
from prelude.base.types import ErrorCall  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.IP")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Data.IP import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Data.IP import _coconut_op_U3e_U2e_U3e  #14 (line in Coconut source)
from prelude.Data.String import fromString  #15 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #16 (line in Coconut source)
from prelude.Network.Socket import SockAddrUnix  #16 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #16 (line in Coconut source)
from prelude.tests.helpers import raised  #17 (line in Coconut source)
from prelude.Text.Read import readMaybe  #18 (line in Coconut source)


v4 = _coconut_complex_partial(read, {1: IPv4}, 2, ())  #21 (line in Coconut source)
v6 = _coconut_complex_partial(read, {1: IPv6}, 2, ())  #22 (line in Coconut source)
range4 = _coconut_complex_partial(read, {1: AddrRange[IPv4]}, 2, ())  #23 (line in Coconut source)
range6 = _coconut_complex_partial(read, {1: AddrRange[IPv6]}, 2, ())  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)

def _some(make: _coconut.typing.Callable[[Random], _coconut_typevar_A_0], n: int=60) -> T.List[_coconut_typevar_A_0]:  #27 (line in Coconut source)
    rng = Random(9)  #28 (line in Coconut source)
    return [make(rng) for _ in range(n)]  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #27 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _v4(rng: Random) -> IPv4:  #32 (line in Coconut source)
    return _coconut_tail_call_of(IPv4)(rng.getrandbits(rng.choice([1, 9, 32])))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v4)  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _v6(rng: Random) -> IPv6:  #35 (line in Coconut source)
    return _coconut_tail_call_of(IPv6)(  #35 (line in Coconut source)
        rng.getrandbits(128) & rng.getrandbits(128) & rng.choice([-1, 0xffff, ~(2**90)]))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_v6)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _range4(rng: Random) -> AddrRange[IPv4]:  #40 (line in Coconut source)
    return _coconut_tail_call_of(makeAddrRange)(_v4(rng), rng.randrange(33))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range4)  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _range6(rng: Random) -> AddrRange[IPv6]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(makeAddrRange)(_v6(rng), rng.randrange(129))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range6)  #43 (line in Coconut source)


def test_showing() -> None:  #46 (line in Coconut source)
    assert show(toIPv4([192, 0, 2, 1])) == "192.0.2.1"  #47 (line in Coconut source)
    shown = {  #48 (line in Coconut source)
        (0x2001, 0xdb8, 0, 0, 0, 0, 0, 1): "2001:db8::1",  #49 (line in Coconut source)
        (0, 0, 0, 0, 0, 0, 0, 0): "::",  #50 (line in Coconut source)
        (0, 0, 0, 0, 0, 0, 0, 1): "::1",  #51 (line in Coconut source)
        (0, 0, 0, 0, 0, 0, 1, 0): "::0.1.0.0",  #52 (line in Coconut source)
        (0, 0, 0, 0, 0, 0xffff, 0xc000, 0x201): "::ffff:192.0.2.1",  #53 (line in Coconut source)
        (1, 0, 0, 2, 0, 0, 0, 3): "1:0:0:2::3",  #54 (line in Coconut source)
        (1, 0, 0, 2, 3, 0, 0, 4): "1::2:3:0:0:4",  #55 (line in Coconut source)
        (1, 0, 2, 3, 4, 5, 6, 7): "1:0:2:3:4:5:6:7"}  #56 (line in Coconut source)
    assert [show(toIPv6(parts)) for parts in shown] == list(shown.values())  #58 (line in Coconut source)
    assert show(makeAddrRange(v4("127.0.2.1"), 8)) == "127.0.0.0/8"  #59 (line in Coconut source)
    assert repr([v4("1.2.3.4"), v6("::1")]) == "[1.2.3.4, ::1]"  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing)  #46 (line in Coconut source)


def test_reading_what_is_shown() -> None:  #63 (line in Coconut source)
    assert all((v4(show(ip)) == ip for ip in _some(_v4)))  #64 (line in Coconut source)
    assert all((v6(show(ip)) == ip for ip in _some(_v6)))  #65 (line in Coconut source)
    assert all((range4(show(r)) == r for r in _some(_range4)))  #66 (line in Coconut source)
    assert all((range6(show(r)) == r for r in _some(_range6)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_what_is_shown)  #63 (line in Coconut source)


def test_reading() -> None:  #70 (line in Coconut source)
    assert v4(" 127.0.0.1") == v4("127.0.0.1")  #71 (line in Coconut source)
    assert v6(" ::1") == v6("::1")  #72 (line in Coconut source)
    assert v6("1:2:3:4:5:6:192.0.2.1") == toIPv6([1, 2, 3, 4, 5, 6, 0xc000, 0x201])  #73 (line in Coconut source)
    assert readMaybe("127.0.0.18446744073709551617", IPv4) == nothing  #74 (line in Coconut source)
    assert readMaybe("127.0.0.01", IPv4) == nothing  #75 (line in Coconut source)
    assert readMaybe("192.0.2.1a", IPv4) == nothing  #76 (line in Coconut source)
    assert readMaybe("192.0.2.1.", IPv4) == nothing  #77 (line in Coconut source)
    assert readMaybe("1:2:3:4:5:6:7:8:9", IPv6) == nothing  #78 (line in Coconut source)
    assert readMaybe("1::2::3", IPv6) == nothing  #79 (line in Coconut source)
    assert readMaybe("192.168.0.1/18446744073709551648", AddrRange[IPv4]) == nothing  #80 (line in Coconut source)
    assert readMaybe("192.168.0.1/33", AddrRange[IPv4]) == nothing  #81 (line in Coconut source)
    assert readMaybe("192.168.0.1/-1", AddrRange[IPv4]) == nothing  #82 (line in Coconut source)
    assert readMaybe("192.168.0.1 /8", AddrRange[IPv4]) == nothing  #83 (line in Coconut source)
    assert range4("192.168.0.1") == AddrRange(v4("192.168.0.1"), 32)  #84 (line in Coconut source)
    assert range6("::ffff:192.0.2.0/120").mlen == 120  #85 (line in Coconut source)
    assert IPv4.__readsPrec__(0, "192.0.2.1 x") == [(v4("192.0.2.1"), " x"),]  #86 (line in Coconut source)
    assert AddrRange.__readsPrec__(0, "192.0.2.0/24 x") == [  #87 (line in Coconut source)
        (range4("192.0.2.0/24"), " x"),]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading)  #70 (line in Coconut source)


def test_reading_either_kind() -> None:  #92 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and IP  #93 (line in Coconut source)
    assert type(read("192.0.2.1", _coconut.Annotated['IP', _coconut_type_expr_0])) is IPv4  #93 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and IP  #94 (line in Coconut source)
    assert type(read("::1", _coconut.Annotated['IP', _coconut_type_expr_1])) is IPv6  #94 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and IP  #95 (line in Coconut source)
    assert readMaybe("x", _coconut.Annotated['IP', _coconut_type_expr_2]) == nothing  #95 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and IPRange  #96 (line in Coconut source)
    assert type(read("10.0.0.0/8", _coconut.Annotated['IPRange', _coconut_type_expr_3]).addr) is IPv4  #96 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and IPRange  #97 (line in Coconut source)
    assert type(read("fe80::/10", _coconut.Annotated['IPRange', _coconut_type_expr_4]).addr) is IPv6  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_either_kind)  #92 (line in Coconut source)


def test_strings() -> None:  #100 (line in Coconut source)
    assert fromString("192.0.2.1", IPv4) == toIPv4([192, 0, 2, 1])  #101 (line in Coconut source)
    assert fromString("::1", IPv6) == toIPv6b([0,] * 15 + [1,])  #102 (line in Coconut source)
    assert fromString("10.0.0.0/8", AddrRange).mlen == 8  #103 (line in Coconut source)
    assert str(raised(lambda: fromString("elsewhere", IPv4))) == (  #104 (line in Coconut source)
        "Data.IP: cannot parse 'elsewhere' as IPv4")  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #100 (line in Coconut source)


def test_parts() -> None:  #109 (line in Coconut source)
    ip = v6("2001:db8::1:2")  #110 (line in Coconut source)
    assert fromIPv4(v4("192.0.2.1")) == [192, 0, 2, 1]  #111 (line in Coconut source)
    assert toIPv4w(0xc0000201) == v4("192.0.2.1")  #112 (line in Coconut source)
    assert fromIPv4w(v4("192.0.2.1")) == 0xc0000201  #113 (line in Coconut source)
    assert fromIPv6(ip) == [0x2001, 0xdb8, 0, 0, 0, 0, 1, 2]  #114 (line in Coconut source)
    assert toIPv6b(fromIPv6b(ip)) == ip  #115 (line in Coconut source)
    assert fromIPv6w(ip) == (0x20010db8, 0, 0, 0x10002)  #116 (line in Coconut source)
    assert toIPv6w(fromIPv6w(ip)) == ip  #117 (line in Coconut source)
    # (only the bits that fit are kept)
    assert toIPv4([256, 257, -1, 4]) == v4("0.1.255.4")  #119 (line in Coconut source)
    assert (isinstance)(raised(lambda: toIPv4([1, 2, 3])), ErrorCall)  #120 (line in Coconut source)
    assert (isinstance)(raised(lambda: toIPv6([1,])), ErrorCall)  #121 (line in Coconut source)
    assert (isinstance)(raised(lambda: toIPv6b([1,])), ErrorCall)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #109 (line in Coconut source)


def test_socket_addresses() -> None:  #125 (line in Coconut source)
    host = tupleToHostAddress((192, 0, 2, 1))  #126 (line in Coconut source)
    assert fromHostAddress(host) == v4("192.0.2.1")  #127 (line in Coconut source)
    assert toHostAddress(v4("192.0.2.1")) == host  #128 (line in Coconut source)
    assert fromSockAddr(SockAddrInet(80, host)) == Just((v4("192.0.2.1"), 80))  #129 (line in Coconut source)
    assert toSockAddr((v4("192.0.2.1"), 80)) == SockAddrInet(80, host)  #130 (line in Coconut source)
    ip = v6("2001:db8::1")  #131 (line in Coconut source)
    assert fromHostAddress6(toHostAddress6(ip)) == ip  #132 (line in Coconut source)
    assert show(toSockAddr((ip, 80))) == "[2001:db8::1]:80"  #133 (line in Coconut source)
    assert fromSockAddr(toSockAddr((ip, 80))) == Just((ip, 80))  #134 (line in Coconut source)
    assert fromSockAddr(SockAddrUnix("/tmp/here")) == nothing  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_socket_addresses)  #125 (line in Coconut source)


def test_mapped_addresses() -> None:  #138 (line in Coconut source)
    assert all((ipv6ToIPv4(ipv4ToIPv6(ip)) == Just(ip) for ip in _some(_v4)))  #139 (line in Coconut source)
    assert ipv6ToIPv4(v6("::192.0.2.1")) == nothing  #140 (line in Coconut source)
    assert ipv6ToIPv4(v6("::1:ffff:c000:201")) == nothing  #141 (line in Coconut source)
    # either kind of an address is the same one
    assert v4("192.0.2.1") == v6("::ffff:192.0.2.1")  #143 (line in Coconut source)
    assert hash(v4("192.0.2.1")) == hash(v6("::ffff:192.0.2.1"))  #144 (line in Coconut source)
    assert v4("192.0.2.1") != v6("::192.0.2.1") < v4("0.0.0.0") < v6("1::")  #145 (line in Coconut source)
    assert v4("0.0.0.1") != 1  #146 (line in Coconut source)
    rs = _some(_range4)  #147 (line in Coconut source)
    assert all(  #148 (line in Coconut source)
        ((x == y, x < y) == (x == ipv4RangeToIPv6(y), x < ipv4RangeToIPv6(y))  #149 (line in Coconut source)
        for x, y in zip(rs, reversed(rs))))  #150 (line in Coconut source)
    assert ipv4RangeToIPv6(range4("192.0.2.0/24")) == range6("::ffff:192.0.2.0/120")  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapped_addresses)  #138 (line in Coconut source)


def test_enumerating() -> None:  #155 (line in Coconut source)
    assert list(enumFrom(maxBound(IPv4))) == [v4("255.255.255.255"),]  #156 (line in Coconut source)
    assert list(enumFrom(maxBound(IPv6))) == [maxBound(IPv6),]  #157 (line in Coconut source)
    assert list(enumFromThen(pred(maxBound(IPv4)), maxBound(IPv4))) == [  #158 (line in Coconut source)
        v4("255.255.255.254"), v4("255.255.255.255")]  #159 (line in Coconut source)
    assert list(enumFromThen(succ(minBound(IPv6)), minBound(IPv6))) == [  #161 (line in Coconut source)
        v6("::1"), v6("::")]  #162 (line in Coconut source)
    assert list(enumFromTo(v6("::2"), v6("::1"))) == []  #164 (line in Coconut source)
    assert list(enumFromTo(v4("10.0.0.254"), v4("10.0.1.1"))) == list(  #165 (line in Coconut source)
        map(v4, ["10.0.0.254", "10.0.0.255", "10.0.1.0", "10.0.1.1"]))  #166 (line in Coconut source)
    assert list(enumFromThenTo(v4("10.0.0.0"), v4("10.0.1.0"), v4("10.0.2.9"))) == list(  #168 (line in Coconut source)
        map(v4, ["10.0.0.0", "10.0.1.0", "10.0.2.0"]))  #169 (line in Coconut source)
    mixed: T.List[T.Any] = list(  #171 (line in Coconut source)
        enumFromTo(T.cast(T.Any, v4("192.0.2.1")), v6("::ffff:192.0.2.2")))  #172 (line in Coconut source)
    assert mixed == [v6("::ffff:192.0.2.1"), v6("::ffff:192.0.2.2")]  #174 (line in Coconut source)
    assert type(mixed[0]) is IPv6  #175 (line in Coconut source)
    assert fromEnum(v6("::1:0")) == 0x10000  #176 (line in Coconut source)
    assert toEnum(0x10000, IPv6) == v6("::1:0")  #177 (line in Coconut source)
    assert (isinstance)(raised(lambda: toEnum(-1, IPv6)), ErrorCall)  #178 (line in Coconut source)
    assert raised(lambda: succ(maxBound(IPv4))) is not None  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enumerating)  #155 (line in Coconut source)


def test_masks() -> None:  #182 (line in Coconut source)
    assert show(intToMask(IPv4, 24)) == "255.255.255.0"  #183 (line in Coconut source)
    assert [intToMask(IPv4, n) for n in (0, 32)] == [minBound(IPv4), maxBound(IPv4)]  #184 (line in Coconut source)
    assert mask(range6("fe80::/10")) == v6("ffc0::")  #185 (line in Coconut source)
    assert masked(v4("192.0.2.1"), v4("255.255.0.0")) == v4("192.0.0.0")  #186 (line in Coconut source)
    assert (addrBits(v4("1.1.1.1")), addrBits(v6("::"))) == (32, 128)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masks)  #182 (line in Coconut source)


def test_ranges() -> None:  #190 (line in Coconut source)
    home = v4("192.0.2.1")  #191 (line in Coconut source)
    assert makeAddrRange(home, 40) == range4("192.0.2.1/32")  #192 (line in Coconut source)
    assert makeAddrRange(home, -1) == range4("0.0.0.0/0")  #193 (line in Coconut source)
    assert makeAddrRange(v6("2001:db8::1"), 200) == range6("2001:db8::1/128")  #194 (line in Coconut source)
    assert [addrRange(home, n) for n in (-1, 33)] == [nothing, nothing]  #195 (line in Coconut source)
    assert addrRange(home, 24) == Just(range4("192.0.2.0/24"))  #196 (line in Coconut source)
    assert addrRangePair(range4("192.0.2.9/24")) == (v4("192.0.2.0"), 24)  #197 (line in Coconut source)
    assert (isMatchedTo)(home, range4("192.0.0.0/16"))  #198 (line in Coconut source)
    assert not (isMatchedTo)(home, range4("192.1.0.0/16"))  #199 (line in Coconut source)
    assert (_coconut_op_U3e_U2e_U3e)(range4("127.0.0.0/8"), range4("127.0.2.0/24"))  #200 (line in Coconut source)
    assert (_coconut_op_U3e_U2e_U3e)(range4("127.0.0.0/8"), range4("127.0.0.0/8"))  #201 (line in Coconut source)
    assert not (_coconut_op_U3e_U2e_U3e)(range4("127.0.2.0/24"), range4("127.0.0.0/8"))  #202 (line in Coconut source)
    assert not (_coconut_op_U3e_U2e_U3e)(range4("127.0.0.0/8"), range4("128.0.0.0/24"))  #203 (line in Coconut source)


# Route tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges)  #190 (line in Coconut source)


_words = [_some(_range4, 40), _some(_range6, 40)]  #209 (line in Coconut source)


def test_a_table_is_the_same_in_any_order() -> None:  #212 (line in Coconut source)
    assert all(  #213 (line in Coconut source)
        (Table.fromList(zip(rs, rs)) == Table.fromList(zip(sorted(rs), sorted(rs)))  #214 (line in Coconut source)
        for rs in _words))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_table_is_the_same_in_any_order)  #212 (line in Coconut source)


def test_a_table_is_sorted() -> None:  #219 (line in Coconut source)
    assert all(  #220 (line in Coconut source)
        (list(map(_coconut.operator.itemgetter((0)), Table.toList(Table.fromList(zip(rs, rs))))) == sorted({*rs})  #221 (line in Coconut source)
        for rs in _words))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_table_is_sorted)  #219 (line in Coconut source)


def test_longest_matches() -> None:  #226 (line in Coconut source)
    table = Table.fromList([  #227 (line in Coconut source)
            (range4("0.0.0.0/0"), "world"),  #229 (line in Coconut source)
            (range4("10.0.0.0/8"), "office"),  #230 (line in Coconut source)
            (range4("10.1.0.0/16"), "lab"),  #231 (line in Coconut source)
            (range4("10.1.2.3"), "me")])  #232 (line in Coconut source)
    asked = ["10.1.2.3", "10.1.2.4", "10.9.9.9", "10.1.0.0/12", "8.8.8.8"]  #235 (line in Coconut source)
    assert [Table.lookup(range4(r), table) for r in asked] == list(  #236 (line in Coconut source)
        map(Just, ["me", "lab", "office", "office", "world"]))  #237 (line in Coconut source)
    assert Table.lookupKeyValue(range4("10.1.2.4"), table) == Just(  #239 (line in Coconut source)
        (range4("10.1.0.0/16"), "lab"))  #240 (line in Coconut source)
    assert [x for _, x in Table.lookupAll(range4("10.1.2.4"), table)] == [  #242 (line in Coconut source)
        "lab", "office", "world"]  #243 (line in Coconut source)
    assert [x for _, x in Table.findMatch(range4("10.0.0.0/8"), table)] == [  #245 (line in Coconut source)
        "office", "lab", "me"]  #246 (line in Coconut source)
    smaller = Table.delete(range4("10.1.0.0/16"), table)  #248 (line in Coconut source)
    assert Table.lookup(range4("10.1.2.4"), smaller) == Just("office")  #249 (line in Coconut source)
    assert Table.lookup(range4("10.1.2.3"), smaller) == Just("me")  #250 (line in Coconut source)
    assert Table.delete(range4("9.0.0.0/8"), table) == table  #251 (line in Coconut source)
    assert Table.lookup(range4("1.2.3.4"), Table.empty) == nothing  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_longest_matches)  #226 (line in Coconut source)


def test_every_lookup_against_a_search() -> None:  #255 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def longest(k: AddrRange[T.Any], rs: _coconut.typing.Iterable[AddrRange[T.Any]]) -> T.Any:  #256 (line in Coconut source)
        return _coconut_tail_call_of(max)((r for r in rs if (_coconut_op_U3e_U2e_U3e)(r, k)), key=((lambda _coconut_obj: _coconut_obj.mlen) if TYPE_CHECKING else _coconut.operator.attrgetter("mlen")), default=None)  #257 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(longest, None, lambda: {"AddrRange": lambda: AddrRange, "T": lambda: T, "_coconut": lambda: _coconut})  #256 (line in Coconut source)


    def all_right(rs: T.List[T.Any], more: T.List[T.Any]) -> bool:  #259 (line in Coconut source)
        table = Table.fromList(((r, r) for r in rs))  #260 (line in Coconut source)
        return all(  #261 (line in Coconut source)
            (Table.lookup(k, table) == (nothing if found is None else Just(found))  #262 (line in Coconut source)
            for k in more  #263 (line in Coconut source)
            for found in (longest(k, rs),))) and all(  #264 (line in Coconut source)
            (sorted(map(_coconut.operator.itemgetter((0)), Table.findMatch(k, table))) == sorted(  #266 (line in Coconut source)
                {r for r in rs if (_coconut_op_U3e_U2e_U3e)(k, r)})  #267 (line in Coconut source)
            for k in more)  #269 (line in Coconut source)
            ) and reduce(lambda t, k: Table.delete(k, t), rs, table) == Table.empty  #270 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #259 (line in Coconut source)


    assert all_right(_words[0], _some(_range4, 150))  #272 (line in Coconut source)
    assert all_right(_words[1], _some(_range6, 150))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_every_lookup_against_a_search)  #255 (line in Coconut source)


def test_folding_tables() -> None:  #276 (line in Coconut source)
    items = [  #277 (line in Coconut source)
        (range4("10.0.0.0/8"), 1),  #278 (line in Coconut source)
        (range4("10.128.0.0/9"), 2),  #279 (line in Coconut source)
        (range4("9.0.0.0/8"), 4)]  #280 (line in Coconut source)
    table = Table.fromList(items)  #282 (line in Coconut source)
    assert list(toList(table)) == [4, 1, 2]  #283 (line in Coconut source)
    assert foldl((_coconut_minus), 0, table) == -7  #284 (line in Coconut source)
    assert foldr(lambda xs, x: (xs, x), (), table) == (4, (1, (2, ())))  #285 (line in Coconut source)
    assert (  #286 (line in Coconut source)
        Table.foldlWithKey(lambda n, k, x: n * k.mlen + x, 0, table) == (4 * 8 + 1) * 9 + 2)  #287 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        Table.foldrWithKey(lambda k, x, n: n * k.mlen + x, 0, table) == (2 * 8 + 1) * 8 + 4)  #290 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), table) == Table.fromList([(k, x * 2) for k, x in items])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folding_tables)  #276 (line in Coconut source)


def test_tables_are_monoids() -> None:  #295 (line in Coconut source)
    (xs, ys) = (list(zip(_words[0][i::2], (i,) * 20)) for i in range(2))  #296 (line in Coconut source)
    x, y = Table.fromList(xs), Table.fromList(ys)  #297 (line in Coconut source)
    assert Table.empty.__mappend__(x) == x == x.__mappend__(Table.empty)  #298 (line in Coconut source)
    assert x.__mappend__(y) == Table.fromList(xs + ys)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables_are_monoids)  #295 (line in Coconut source)


def test_ranges_with_other_bits() -> None:  #302 (line in Coconut source)
    home = v4("10.0.0.1")  #303 (line in Coconut source)
    table = Table.fromList([(AddrRange(home, 8), 1), (AddrRange(home, 16), 2)])  #304 (line in Coconut source)
    assert Table.toList(table) == [(range4("10.0.0.0/8"), 1), (range4("10.0.0.0/16"), 2)]  #305 (line in Coconut source)
    errors = [  #306 (line in Coconut source)
        raised(lambda: Table.insert(AddrRange(ip, n), 0, Table.empty))  #307 (line in Coconut source)
        for ip, n in ((home, -1), (home, 33), (v6("::"), 129))]  #308 (line in Coconut source)
    assert all(((isinstance)(e, ErrorCall) for e in errors))  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ranges_with_other_bits)  #302 (line in Coconut source)
