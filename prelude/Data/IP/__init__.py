#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63ffb060

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/IP/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IP (the iproute package): the addresses of the internet, and ranges of
them.

    from prelude.Data.IP import AddrRange, IP, IPv4, isMatchedTo, toIPv4

    home = toIPv4([192, 168, 0, 1])
    show(home) == "192.168.0.1"
    read("192.168.0.1", IPv4) == home
    isMatchedTo(home, read("192.168.0.0/16", AddrRange[IPv4]))

An IPv4 is an IP as it is, without a constructor around it, and so is an IPv6;
likewise, an IPRange is an AddrRange of either. In Haskell, those are types of
their own, in which an IPv4 address is the same as its IPv4-mapped IPv6
address (::ffff:192.168.0.1), and so they are here.

prelude.Data.IP.RouteTable has maps from ranges, which find the longest that
matches an address.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import re as _re  #21 (line in Coconut source)
import sys as _sys  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)
from ipaddress import IPv4Address  #24 (line in Coconut source)
from ipaddress import IPv6Address  #24 (line in Coconut source)

from prelude.base.enum import enumFromThenTo  #26 (line in Coconut source)
from prelude.base.enum import enumFromTo  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import error  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress  #28 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress6  #28 (line in Coconut source)
from prelude.Network.Socket.Types import PortNumber  #28 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #28 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #28 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet6  #28 (line in Coconut source)


# Addresses:


@_coconut_tco  #41 (line in Coconut source)
def _bytes_to_int(parts: _coconut.typing.Iterable[int], size: int) -> int:  #41 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(  #41 (line in Coconut source)
        b"".join(((part % 256**size).to_bytes(size, "big") for part in parts)), "big")  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes_to_int)  #41 (line in Coconut source)


def _int_to_parts(word: int, size: int, count_: int) -> T.List[int]:  #46 (line in Coconut source)
    return [word >> 8 * size * i & 256**size - 1 for i in reversed(range(count_))]  #47 (line in Coconut source)


#: what's added to an IPv4 address to map it into IPv6
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_to_parts)  #46 (line in Coconut source)


_MAPPED = 0xffff << 32  #52 (line in Coconut source)


class _Address():  #55 (line in Coconut source)
    """What both kinds of addresses, which hold their bits as an int, have in common."""  #56 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)

    word: int  #59 (line in Coconut source)
    #: how many bits there are
    _bits: T.ClassVar[int]  #61 (line in Coconut source)

    def __show__(self) -> str:  #63 (line in Coconut source)
        ...  #63 (line in Coconut source)


    def __fromEnum__(self) -> int:  #65 (line in Coconut source)
        return self.word  #65 (line in Coconut source)


    @classmethod  #67 (line in Coconut source)
    @_coconut_tco  # type: ignore  #68 (line in Coconut source)
    def __toEnum__(cls, n: int) -> T.Any:  # type: ignore  #68 (line in Coconut source)
        if 0 <= n < 2**cls._bits:  # type: ignore  #68 (line in Coconut source)
            return _coconut_tail_call_of(cls)(n)  # type: ignore  #68 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Prelude.Enum.{cls.__name__}.toEnum: bad argument")  # type: ignore  #68 (line in Coconut source)


    @classmethod  #74 (line in Coconut source)
    @_coconut_tco  # type: ignore  #75 (line in Coconut source)
    def __minBound__(cls) -> T.Any:  # type: ignore  #75 (line in Coconut source)
        return _coconut_tail_call_of(cls)(0)  # type: ignore  #75 (line in Coconut source)


    @classmethod  #77 (line in Coconut source)
    @_coconut_tco  # type: ignore  #78 (line in Coconut source)
    def __maxBound__(cls) -> T.Any:  # type: ignore  #78 (line in Coconut source)
        return _coconut_tail_call_of(cls)(2**cls._bits - 1)  # type: ignore  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #78 (line in Coconut source)

def _wide(address: T.Any) -> int:  #81 (line in Coconut source)
    """The bits of an address as IPv6, by which addresses are compared."""  #82 (line in Coconut source)
    return address.word + _MAPPED if (isinstance)(address, IPv4) else address.word  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wide)  #81 (line in Coconut source)


def _same(x: T.Any, y: T.Any) -> bool:  #86 (line in Coconut source)
    return (_coconut.isinstance)(y, _Address) and _wide(x) == _wide(y)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #86 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    class _coconut_data_fields_IPv4(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("IPv4", [("word", 'int')])):  #90 (line in Coconut source)
        pass  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    _coconut_data_fields_IPv4 = _coconut.NamedTuple("IPv4", [("word", 'int')])  #90 (line in Coconut source)
@derive_data_methods  #89 (line in Coconut source)
class IPv4(_coconut_data_fields_IPv4, _Address):  #90 (line in Coconut source)
    """
    newtype IPv4
    -- show(ip) is 192.0.2.1, and read("192.0.2.1", IPv4) makes one
    """  #94 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('word',)  #90 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        word: int  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (word,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #90 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #90 (line in Coconut source)
        __iter_getitem__ = None  #90 (line in Coconut source)
    _bits = 32  #95 (line in Coconut source)

    @_coconut_tco  #97 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_same)(self, other)  #97 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #99 (line in Coconut source)
        return not _same(self, other)  #99 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #101 (line in Coconut source)
        return _wide(self) < _wide(other)  #101 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #103 (line in Coconut source)
        return _wide(self) <= _wide(other)  #103 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #105 (line in Coconut source)
        return _wide(self) > _wide(other)  #105 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #107 (line in Coconut source)
        return _wide(self) >= _wide(other)  #107 (line in Coconut source)


    def __hash__(self) -> int:  #109 (line in Coconut source)
        return hash(_wide(self))  #109 (line in Coconut source)


    def __show__(self) -> str:  #111 (line in Coconut source)
        return str(IPv4Address(self.word))  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __repr__(self) -> str:  #113 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __enumFromTo__(self, last: IP) -> _coconut.typing.Iterable[IP]:  #115 (line in Coconut source)
        if (isinstance)(last, IPv6):  #117 (line in Coconut source)
            return _coconut_tail_call_of(enumFromTo)(ipv4ToIPv6(self), last)  #116 (line in Coconut source)
        return map(IPv4, range(self.word, last.word + 1))  #118 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __enumFromThenTo__(self, then: IP, last: IP) -> _coconut.typing.Iterable[IP]:  #121 (line in Coconut source)
        if (isinstance)(then, IPv4) and (isinstance)(last, IPv4):  #123 (line in Coconut source)
            return _coconut_tail_call_of(_enumerated)(IPv4, self, then, last)  #122 (line in Coconut source)
        return _coconut_tail_call_of(enumFromThenTo)(ipv4ToIPv6(self), _as_v6(then), _as_v6(last))  #124 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[IPv4, str])]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(IPv4, IPv4Address, s)  #128 (line in Coconut source)


    @staticmethod  #130 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def __fromString__(s: str) -> IPv4:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_read_or_error)(IPv4, "IPv4", s)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('word',))  #131 (line in Coconut source)

if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_IPv6(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("IPv6", [("word", 'int')])):  #135 (line in Coconut source)
        pass  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _coconut_data_fields_IPv6 = _coconut.NamedTuple("IPv6", [("word", 'int')])  #135 (line in Coconut source)
@derive_data_methods  #134 (line in Coconut source)
class IPv6(_coconut_data_fields_IPv6, _Address):  #135 (line in Coconut source)
    """
    data IPv6
    -- show(ip) is 2001:db8::1, and read("2001:db8::1", IPv6) makes one
    """  #139 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('word',)  #135 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        word: int  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (word,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #135 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #135 (line in Coconut source)
        __iter_getitem__ = None  #135 (line in Coconut source)
    _bits = 128  #140 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_same)(self, other)  #142 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #144 (line in Coconut source)
        return not _same(self, other)  #144 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #146 (line in Coconut source)
        return _wide(self) < _wide(other)  #146 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #148 (line in Coconut source)
        return _wide(self) <= _wide(other)  #148 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #150 (line in Coconut source)
        return _wide(self) > _wide(other)  #150 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #152 (line in Coconut source)
        return _wide(self) >= _wide(other)  #152 (line in Coconut source)


    def __hash__(self) -> int:  #154 (line in Coconut source)
        return hash(_wide(self))  #154 (line in Coconut source)


    def __show__(self) -> str:  #156 (line in Coconut source)
        # (Python's versions differ in how they show an IPv4 address that's in one)
        return (f"::ffff:{IPv4Address(self.word & 0xffffffff)}"  #158 (line in Coconut source)
            if self.word >> 32 == 0xffff  #159 (line in Coconut source)
            else f"::{IPv4Address(self.word)}"  #160 (line in Coconut source)
            if 0x10000 <= self.word < 2**32  #161 (line in Coconut source)
            else str(IPv6Address(self.word)))  #162 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __repr__(self) -> str:  #165 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #165 (line in Coconut source)


    def __enumFromTo__(self, last: IP) -> _coconut.typing.Iterable[IPv6]:  #167 (line in Coconut source)
        return map(  #167 (line in Coconut source)
            IPv6, range(self.word, _wide(last) + 1))  #168 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __enumFromThenTo__(self, then: IP, last: IP) -> _coconut.typing.Iterable[IPv6]:  #171 (line in Coconut source)
        return _coconut_tail_call_of(_enumerated)(  #171 (line in Coconut source)
            IPv6, self, _as_v6(then), _as_v6(last))  #172 (line in Coconut source)


    @staticmethod  #175 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[IPv6, str])]:  #176 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(IPv6, IPv6Address, s)  #176 (line in Coconut source)


    @staticmethod  #178 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def __fromString__(s: str) -> IPv6:  #179 (line in Coconut source)
        return _coconut_tail_call_of(_read_or_error)(IPv6, "IPv6", s)  #179 (line in Coconut source)


    #: data IP = IPv4 IPv4 | IPv6 IPv6
    #: -- read("::1", type IP) reads either

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('word',))  #179 (line in Coconut source)

if TYPE_CHECKING:  #184 (line in Coconut source)
    IP = _coconut.TypeAliasType("IP", '_coconut.typing.Union[IPv4, IPv6]')  # type: _coconut.typing.TypeAlias  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    IP = _coconut_type_alias('IP', '_coconut.typing.Union[IPv4, IPv6]', _coconut.globals())  #184 (line in Coconut source)



@_coconut_tco  #187 (line in Coconut source)
def _as_v6(address: IP) -> IPv6:  #187 (line in Coconut source)
    return _coconut_tail_call_of(IPv6)(_wide(address))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_v6)  #187 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #190 (line in Coconut source)

def _enumerated(  #190 (line in Coconut source)
    kind: _coconut.typing.Callable[[int], _coconut_typevar_A_0],  #191 (line in Coconut source)
    first: _Address,  #192 (line in Coconut source)
    then: _Address,  #193 (line in Coconut source)
    last: _Address) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #194 (line in Coconut source)
    # (in Haskell, enumerating the same address over and over never ends)
    _coconut_where_step_0 = then.word - first.word or error("Data.IP: enumerating by nothing")  #197 (line in Coconut source)


    # Reading:


    #: an address, with nothing right after it that could be more of one
    return map(kind, range(first.word, last.word + (1 if _coconut_where_step_0 > 0 else -1), _coconut_where_step_0))  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enumerated)  #190 (line in Coconut source)


_address_pattern = _re.compile(r" *([0-9A-Fa-f:.]+)")  #204 (line in Coconut source)

#: the length of a range's mask
_length_pattern = _re.compile(r"/(0|[1-9][0-9]*)")  #207 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #210 (line in Coconut source)

def _reads(kind: _coconut.typing.Callable[[int], _coconut_typevar_A_1], parse: _coconut.typing.Callable[[str], T.Any], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #210 (line in Coconut source)
    """reads, for an address of that kind."""  #211 (line in Coconut source)
    found = _address_pattern.match(s)  #212 (line in Coconut source)
    if found is None:  #213 (line in Coconut source)
        return []  #214 (line in Coconut source)
    parsed = safe_call(parse, found.group(1))  #215 (line in Coconut source)
    return (  #216 (line in Coconut source)
        [(kind(int(T.cast(T.Any, parsed.result))), s[found.end():]),] if parsed else [])  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads)  #210 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _read_or_error(tp: T.Any, name: str, s: str) -> T.Any:  #221 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, rest in tp.__readsPrec__(0, s) if not rest.strip()]  #222 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #223 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #223 (line in Coconut source)
        x = _coconut.unmatched  #223 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #223 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #223 (line in Coconut source)
        _coconut_case_match_check_0 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_0:  #223 (line in Coconut source)
        x = _coconut_match_set_name_x  #223 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #223 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #223 (line in Coconut source)
        return x  #223 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.IP: cannot parse {s!r} as {name}")  #224 (line in Coconut source)


# What they're made of:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_or_error)  #221 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def toIPv4(parts: _coconut.typing.Sequence[int]) -> IPv4:  #230 (line in Coconut source)
    """
    toIPv4 :: [Int] -> IPv4
    -- toIPv4([192, 0, 2, 1])
    """  #234 (line in Coconut source)
    if len(parts) == 4:  #235 (line in Coconut source)
        return _coconut_tail_call_of(IPv4)(_bytes_to_int(parts, 1))  #235 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #235 (line in Coconut source)
        "IPv4 field list length != 4")  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIPv4)  #230 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def toIPv4w(word: int) -> IPv4:  #240 (line in Coconut source)
    """toIPv4w :: Word32 -> IPv4 -- toIPv4w(0xc0000201) is 192.0.2.1"""  #241 (line in Coconut source)
    return _coconut_tail_call_of(IPv4)(word % 2**32)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIPv4w)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def fromIPv4(ip: IPv4) -> T.List[int]:  #245 (line in Coconut source)
    """fromIPv4 :: IPv4 -> [Int]"""  #246 (line in Coconut source)
    return _coconut_tail_call_of(_int_to_parts)(ip.word, 1, 4)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIPv4)  #245 (line in Coconut source)


def fromIPv4w(ip: IPv4) -> int:  #250 (line in Coconut source)
    """fromIPv4w :: IPv4 -> Word32"""  #251 (line in Coconut source)
    return ip.word  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIPv4w)  #250 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def toIPv6(parts: _coconut.typing.Sequence[int]) -> IPv6:  #255 (line in Coconut source)
    """
    toIPv6 :: [Int] -> IPv6
    -- toIPv6([0x2001, 0xdb8, 0, 0, 0, 0, 0, 1])
    """  #259 (line in Coconut source)
    if len(parts) == 8:  #260 (line in Coconut source)
        return _coconut_tail_call_of(IPv6)(_bytes_to_int(parts, 2))  #260 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #260 (line in Coconut source)
        "toIPv6 field list length != 8")  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIPv6)  #255 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def toIPv6b(parts: _coconut.typing.Sequence[int]) -> IPv6:  #265 (line in Coconut source)
    """toIPv6b :: [Int] -> IPv6 -- from sixteen bytes"""  #266 (line in Coconut source)
    if len(parts) == 16:  #267 (line in Coconut source)
        return _coconut_tail_call_of(IPv6)(_bytes_to_int(parts, 1))  #267 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #267 (line in Coconut source)
        "toIPv6b field list length != 16")  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIPv6b)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def toIPv6w(words: (_coconut.typing.Tuple[int, int, int, int])) -> IPv6:  #272 (line in Coconut source)
    """toIPv6w :: (Word32, Word32, Word32, Word32) -> IPv6"""  #273 (line in Coconut source)
    return _coconut_tail_call_of(IPv6)(_bytes_to_int(words, 4))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIPv6w)  #272 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def fromIPv6(ip: IPv6) -> T.List[int]:  #277 (line in Coconut source)
    """fromIPv6 :: IPv6 -> [Int]"""  #278 (line in Coconut source)
    return _coconut_tail_call_of(_int_to_parts)(ip.word, 2, 8)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIPv6)  #277 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def fromIPv6b(ip: IPv6) -> T.List[int]:  #282 (line in Coconut source)
    """fromIPv6b :: IPv6 -> [Int] -- sixteen bytes"""  #283 (line in Coconut source)
    return _coconut_tail_call_of(_int_to_parts)(ip.word, 1, 16)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIPv6b)  #282 (line in Coconut source)


def fromIPv6w(ip: IPv6) -> (_coconut.typing.Tuple[int, int, int, int]):  #287 (line in Coconut source)
    """fromIPv6w :: IPv6 -> (Word32, Word32, Word32, Word32)"""  #288 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int, int])  #289 (line in Coconut source)
    return T.cast(_coconut.Annotated['(_coconut.tuple[int, int, int, int])', _coconut_type_expr_0], tuple(_int_to_parts(ip.word, 4, 4)))  #289 (line in Coconut source)


# Sockets' addresses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIPv6w)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def fromHostAddress(host: HostAddress) -> IPv4:  #295 (line in Coconut source)
    """fromHostAddress :: HostAddress -> IPv4"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(IPv4)(int.from_bytes(host.to_bytes(4, _sys.byteorder), "big"))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromHostAddress)  #295 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def toHostAddress(ip: IPv4) -> HostAddress:  #300 (line in Coconut source)
    """toHostAddress :: IPv4 -> HostAddress"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(ip.word.to_bytes(4, "big"), _sys.byteorder)  #302 (line in Coconut source)


#: fromHostAddress6 :: HostAddress6 -> IPv6
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHostAddress)  #300 (line in Coconut source)


fromHostAddress6: _coconut.typing.Callable[[HostAddress6], IPv6] = toIPv6w  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)

#: toHostAddress6 :: IPv6 -> HostAddress6
toHostAddress6: _coconut.typing.Callable[[IPv6], HostAddress6] = fromIPv6w  #309 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #309 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def ipv4ToIPv6(ip: IPv4) -> IPv6:  #312 (line in Coconut source)
    """
    ipv4ToIPv6 :: IPv4 -> IPv6
    -- the IPv4-mapped address: ::ffff:192.0.2.1
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_as_v6)(ip)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipv4ToIPv6)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def ipv6ToIPv4(ip: IPv6) -> Maybe[IPv4]:  #320 (line in Coconut source)
    """
    ipv6ToIPv4 :: IPv6 -> Maybe IPv4
    -- if it's IPv4-mapped
    """  #324 (line in Coconut source)
    if ip.word >> 32 == 0xffff:  #325 (line in Coconut source)
        return _coconut_tail_call_of(Just)(IPv4(ip.word - _MAPPED))  #325 (line in Coconut source)
    return nothing  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipv6ToIPv4)  #320 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def fromSockAddr(address: SockAddr) -> Maybe[(_coconut.typing.Tuple[IP, PortNumber])]:  #328 (line in Coconut source)
        """fromSockAddr :: SockAddr -> Maybe (IP, PortNumber)"""  #328 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #331 (line in Coconut source)
            _coconut_case_port_0 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet)(address))[0]  #331 (line in Coconut source)
            _coconut_case_host_0 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet)(address))[1]  #331 (line in Coconut source)
            return Just((fromHostAddress(_coconut_case_host_0), _coconut_case_port_0))  #331 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #332 (line in Coconut source)
            _coconut_case_port_1 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet6)(address))[0]  #332 (line in Coconut source)
            _coconut_case_host_1 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet6)(address))[2]  #332 (line in Coconut source)
            return Just((fromHostAddress6(_coconut_case_host_1), _coconut_case_port_1))  #332 (line in Coconut source)
        return nothing  #333 (line in Coconut source)


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'SockAddr', "return": 'Maybe[(_coconut.typing.Tuple[IP, PortNumber])]'})  #328 (line in Coconut source)
    def fromSockAddr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """fromSockAddr :: SockAddr -> Maybe (IP, PortNumber)"""  #328 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        if not _coconut_match_check_0:  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SockAddrInet if TYPE_CHECKING or _coconut_type(SockAddrInet) is _coconut_type else _coconut_checkable(SockAddrInet)):  #331 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_1[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_1[1]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_0 = True  #331 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #331 (line in Coconut source)
                        _coconut_match_check_0 = None  #331 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SockAddrInet, 'SockAddrInet', 2, ())  #331 (line in Coconut source)
            if _coconut_match_check_0:  #331 (line in Coconut source)
                port = _coconut_match_set_name_port  #331 (line in Coconut source)
                host = _coconut_match_set_name_host  #331 (line in Coconut source)

                return _coconut_tail_call_of(Just)((fromHostAddress(host), port))  #331 (line in Coconut source)

        if not _coconut_match_check_0:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SockAddrInet6 if TYPE_CHECKING or _coconut_type(SockAddrInet6) is _coconut_type else _coconut_checkable(SockAddrInet6)):  #332 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_3[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_3[2]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_0 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #332 (line in Coconut source)
                        _coconut_match_check_0 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, SockAddrInet6, 'SockAddrInet6', 4, ())  #332 (line in Coconut source)
            if _coconut_match_check_0:  #332 (line in Coconut source)
                port = _coconut_match_set_name_port  #332 (line in Coconut source)
                host = _coconut_match_set_name_host  #332 (line in Coconut source)

                return _coconut_tail_call_of(Just)((fromHostAddress6(host), port))  #332 (line in Coconut source)

        if not _coconut_match_check_0:  #333 (line in Coconut source)
            if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_0 = True  #333 (line in Coconut source)
            if _coconut_match_check_0:  #333 (line in Coconut source)

                return nothing  #333 (line in Coconut source)



        if not _coconut_match_check_0:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromSockAddr', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #328 (line in Coconut source)




@_coconut_tco  #336 (line in Coconut source)
def toSockAddr(address: (_coconut.typing.Tuple[IP, PortNumber])) -> SockAddr:  #336 (line in Coconut source)
    """toSockAddr :: (IP, PortNumber) -> SockAddr"""  #337 (line in Coconut source)
    _coconut_case_match_to_1 = address  #338 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #339 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #339 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #339 (line in Coconut source)
        _coconut_match_set_name_ip = _coconut.unmatched  #339 (line in Coconut source)
        _coconut_match_set_name_port = _coconut.unmatched  #339 (line in Coconut source)
        ip = _coconut.unmatched  #339 (line in Coconut source)
        port = _coconut.unmatched  #339 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and ((isinstance)(_coconut_case_match_to_1[0], IPv4)):  #339 (line in Coconut source)
        _coconut_match_set_name_ip = _coconut_case_match_to_1[0]  #339 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_case_match_to_1[1]  #339 (line in Coconut source)
        _coconut_case_match_check_1 = True  #339 (line in Coconut source)
    if _coconut_case_match_check_1:  #339 (line in Coconut source)
        ip = _coconut_match_set_name_ip  #339 (line in Coconut source)
        port = _coconut_match_set_name_port  #339 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #339 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ip `isinstance` IPv4, port)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #339 (line in Coconut source)
        return _coconut_tail_call_of(SockAddrInet)(port, toHostAddress(ip))  #339 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #340 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #340 (line in Coconut source)
            _coconut_match_set_name_ip = _coconut.unmatched  #340 (line in Coconut source)
            _coconut_match_set_name_port = _coconut.unmatched  #340 (line in Coconut source)
            ip = _coconut.unmatched  #340 (line in Coconut source)
            port = _coconut.unmatched  #340 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #340 (line in Coconut source)
            _coconut_match_set_name_ip = _coconut_case_match_to_1[0]  #340 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_case_match_to_1[1]  #340 (line in Coconut source)
            _coconut_case_match_check_1 = True  #340 (line in Coconut source)
        if _coconut_case_match_check_1:  #340 (line in Coconut source)
            ip = _coconut_match_set_name_ip  #340 (line in Coconut source)
            port = _coconut_match_set_name_port  #340 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #340 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ip, port)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #340 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #340 (line in Coconut source)
            return _coconut_tail_call_of(SockAddrInet6)(port, 0, toHostAddress6(_as_v6(ip)), 0)  #340 (line in Coconut source)


    # Ranges:


    raise _coconut_MatchError('match address:', _coconut_case_match_to_1)  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSockAddr)  #336 (line in Coconut source)


class Addr(T.Protocol):  #346 (line in Coconut source)
    """
    class Eq a => Addr a where
        masked :: a -> a -> a
        intToMask :: Int -> a
        addrBits :: a -> Int
    -- IPv4 and IPv6
    """  #353 (line in Coconut source)
    word: int  #354 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #354 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #354 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='IP', infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def masked(ip: _coconut_typevar_A_2, m: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #357 (line in Coconut source)
    """
    masked :: Addr a => a -> a -> a
    -- the bits of an address that are in a mask
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(type(ip))(ip.word & m.word)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(masked)  #357 (line in Coconut source)


def addrBits(ip: IP) -> int:  #365 (line in Coconut source)
    """
    addrBits :: Addr a => a -> Int
    -- 32 or 128
    """  #369 (line in Coconut source)
    return ip._bits  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addrBits)  #365 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", bound='IP', infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def intToMask(tp: type[_coconut_typevar_A_3], length: int) -> _coconut_typevar_A_3:  #373 (line in Coconut source)
    """
    intToMask :: Addr a => Int -> a
    -- the mask with that many bits: intToMask(IPv4, 24) is 255.255.255.0
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(tp)(2**tp._bits - 2**(tp._bits - max(0, min(length, tp._bits))))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intToMask)  #373 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #382 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    class _coconut_data_fields_AddrRange(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_A_4', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #382 (line in Coconut source)
        __match_args__ = ('addr', 'mlen')  #382 (line in Coconut source)
        def __new__(cls, addr: '_coconut_typevar_A_4', mlen: 'int'):  #382 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def addr(self) -> '_coconut_typevar_A_4':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def mlen(self) -> 'int':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    class _coconut_data_fields_AddrRange(_coconut.NamedTuple("AddrRange", [("addr", '_coconut_typevar_A_4'), ("mlen", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #382 (line in Coconut source)
        __slots__ = ()  #382 (line in Coconut source)
@derive_data_methods  #381 (line in Coconut source)
class AddrRange(_coconut_data_fields_AddrRange[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #382 (line in Coconut source)
    """
    data AddrRange a = AddrRange { addr :: a, mlen :: Int }
    -- the addresses that start with an address's first bits. makeAddrRange makes one
    --  without the rest of its bits, as reading one does; it's shown as 192.0.2.0/24
    """  #387 (line in Coconut source)

    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('addr', 'mlen')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        addr: _coconut_typevar_A_4  #382 (line in Coconut source)
        mlen: int  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addr, mlen,) = _coconut.data_field_getters(2)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #389 (line in Coconut source)
        return ((isinstance)(other, AddrRange) and _range_key(self) == _range_key(other))  #390 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #393 (line in Coconut source)
        return not self == other  #393 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #395 (line in Coconut source)
        return _range_key(self) < _range_key(other)  #395 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #397 (line in Coconut source)
        return _range_key(self) <= _range_key(other)  #397 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #399 (line in Coconut source)
        return _range_key(self) > _range_key(other)  #399 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #401 (line in Coconut source)
        return _range_key(self) >= _range_key(other)  #401 (line in Coconut source)


    def __hash__(self) -> int:  #403 (line in Coconut source)
        return hash(_range_key(self))  #403 (line in Coconut source)


    def __show__(self) -> str:  #405 (line in Coconut source)
        return f"{self.addr!r}/{self.mlen}"  #405 (line in Coconut source)


    @_coconut_tco  #407 (line in Coconut source)
    def __repr__(self) -> str:  #407 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #407 (line in Coconut source)


    @staticmethod  #409 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[AddrRange[T.Any], str])]:  #410 (line in Coconut source)
        return [found  #411 (line in Coconut source)
            for ip, rest in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (lambda: IPv4.__readsPrec__(d, s), lambda: IPv6.__readsPrec__(d, s)))  #412 (line in Coconut source)
            for found in _with_length(ip, rest)]  #413 (line in Coconut source)


    @staticmethod  #416 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    def __fromString__(s: str) -> AddrRange[T.Any]:  #417 (line in Coconut source)
        return _coconut_tail_call_of(_read_or_error)(  #417 (line in Coconut source)
            AddrRange, "AddrRange", s)  #418 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addr', 'mlen'))  #417 (line in Coconut source)

def _range_key(r: AddrRange[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #422 (line in Coconut source)
    return (_wide(r.addr), r.mlen + 128 - r.addr._bits)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range_key)  #422 (line in Coconut source)


def _with_length(ip: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[AddrRange[T.Any], str])]:  #427 (line in Coconut source)
    """The range that starts with that address and goes on with its length, if it's a possible one."""  #428 (line in Coconut source)
    found = _length_pattern.match(rest)  #429 (line in Coconut source)
    length = int(found.group(1)) if found else addrBits(ip)  #430 (line in Coconut source)
    return [(makeAddrRange(ip, length), rest[found.end() if found else 0:]),] if (  #431 (line in Coconut source)
        length <= addrBits(ip)  #432 (line in Coconut source)
        ) else []  #433 (line in Coconut source)


#: data IPRange = IPv4Range (AddrRange IPv4) | IPv6Range (AddrRange IPv6)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #427 (line in Coconut source)


if TYPE_CHECKING:  #437 (line in Coconut source)
    IPRange = _coconut.TypeAliasType("IPRange", '_coconut.typing.Union[AddrRange[IPv4], AddrRange[IPv6]]')  # type: _coconut.typing.TypeAlias  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    IPRange = _coconut_type_alias('IPRange', '_coconut.typing.Union[AddrRange[IPv4], AddrRange[IPv6]]', _coconut.globals())  #437 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", bound='IP', infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def makeAddrRange(ip: _coconut_typevar_A_5, length: int) -> AddrRange[_coconut_typevar_A_5]:  #440 (line in Coconut source)
    """
    makeAddrRange :: Addr a => a -> Int -> AddrRange a
    -- makeAddrRange(read("127.0.2.1", IPv4), 8) is 127.0.0.0/8
    """  #444 (line in Coconut source)
    _coconut_where_kept_0 = max(0, min(addrBits(ip), length))  #446 (line in Coconut source)


    return _coconut_tail_call_of(AddrRange)(masked(ip, intToMask(type(ip), _coconut_where_kept_0)), _coconut_where_kept_0)  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAddrRange)  #440 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", bound='IP', infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def addrRange(ip: _coconut_typevar_A_6, length: int) -> Maybe[AddrRange[_coconut_typevar_A_6]]:  #449 (line in Coconut source)
    """
    addrRange :: Addr a => a -> Int -> Maybe (AddrRange a)
    -- if a mask can have that length
    """  #453 (line in Coconut source)
    if 0 <= length <= addrBits(ip):  #454 (line in Coconut source)
        return _coconut_tail_call_of(Just)(makeAddrRange(ip, length))  #454 (line in Coconut source)
    return nothing  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addrRange)  #449 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", bound='IP', infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def mask(r: AddrRange[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #457 (line in Coconut source)
    """mask :: Addr a => AddrRange a -> a"""  #458 (line in Coconut source)
    return _coconut_tail_call_of(intToMask)(type(r.addr), r.mlen)  #459 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #457 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", bound='IP', infer_variance=True)  #465 (line in Coconut source)

def _coconut_op_U3e_U2e_U3e(outer: AddrRange[_coconut_typevar_A_8], inner: AddrRange[_coconut_typevar_A_8]) -> bool:  #465 (line in Coconut source)
    """
    (>:>) :: Addr a => AddrRange a -> AddrRange a -> Bool
    -- whether the first range has all of the second (Coconut's operators can't
    --  have a colon)
    """  #470 (line in Coconut source)
    return outer.mlen <= inner.mlen and masked(inner.addr, mask(outer)) == outer.addr  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2e_U3e)  #465 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", bound='IP', infer_variance=True)  #474 (line in Coconut source)

def isMatchedTo(ip: _coconut_typevar_A_9, r: AddrRange[_coconut_typevar_A_9]) -> bool:  #474 (line in Coconut source)
    """
    isMatchedTo :: Addr a => a -> AddrRange a -> Bool
    -- whether an address is in a range
    """  #478 (line in Coconut source)
    return masked(ip, mask(r)) == r.addr  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMatchedTo)  #474 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #482 (line in Coconut source)

def addrRangePair(r: AddrRange[_coconut_typevar_A_10]) -> (_coconut.typing.Tuple[_coconut_typevar_A_10, int]):  #482 (line in Coconut source)
    """addrRangePair :: AddrRange a -> (a, Int)"""  #483 (line in Coconut source)
    return (r.addr, r.mlen)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addrRangePair)  #482 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def ipv4RangeToIPv6(r: AddrRange[IPv4]) -> AddrRange[IPv6]:  #487 (line in Coconut source)
    """
    ipv4RangeToIPv6 :: AddrRange IPv4 -> AddrRange IPv6
    -- 192.0.2.0/24 as ::ffff:192.0.2.0/120
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(makeAddrRange)(ipv4ToIPv6(r.addr), r.mlen + 96)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipv4RangeToIPv6)  #487 (line in Coconut source)


__all__ = [  #495 (line in Coconut source)
    "IP",  #496 (line in Coconut source)
    "IPv4",  #497 (line in Coconut source)
    "toIPv4",  #498 (line in Coconut source)
    "toIPv4w",  #499 (line in Coconut source)
    "fromIPv4",  #500 (line in Coconut source)
    "fromIPv4w",  #501 (line in Coconut source)
    "fromHostAddress",  #502 (line in Coconut source)
    "toHostAddress",  #503 (line in Coconut source)
    "IPv6",  #504 (line in Coconut source)
    "toIPv6",  #505 (line in Coconut source)
    "toIPv6b",  #506 (line in Coconut source)
    "toIPv6w",  #507 (line in Coconut source)
    "fromIPv6",  #508 (line in Coconut source)
    "fromIPv6b",  #509 (line in Coconut source)
    "fromIPv6w",  #510 (line in Coconut source)
    "fromHostAddress6",  #511 (line in Coconut source)
    "toHostAddress6",  #512 (line in Coconut source)
    "ipv4ToIPv6",  #513 (line in Coconut source)
    "ipv6ToIPv4",  #514 (line in Coconut source)
    "fromSockAddr",  #515 (line in Coconut source)
    "toSockAddr",  #516 (line in Coconut source)
    "IPRange",  #517 (line in Coconut source)
    "AddrRange",  #518 (line in Coconut source)
    "mask",  #519 (line in Coconut source)
    "Addr",  #520 (line in Coconut source)
    "masked",  #521 (line in Coconut source)
    "intToMask",  #522 (line in Coconut source)
    "addrBits",  #523 (line in Coconut source)
    "makeAddrRange",  #524 (line in Coconut source)
    "addrRange", "_coconut_op_U3e_U2e_U3e",  #525 (line in Coconut source)
    "isMatchedTo",  #527 (line in Coconut source)
    "addrRangePair",  #528 (line in Coconut source)
    "ipv4RangeToIPv6"]  #529 (line in Coconut source)
