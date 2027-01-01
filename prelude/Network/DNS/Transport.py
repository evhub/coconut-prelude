#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef859c90

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/DNS/Transport.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Transport (the dns package): asking servers, over UDP first, and
over TCP if the answer doesn't fit.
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



from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.ioerror import annotateIOError  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCancel  #10 (line in Coconut source)
from prelude.Control.Exception import bracket  #11 (line in Coconut source)
from prelude.Control.Exception import catch  #11 (line in Coconut source)
from prelude.Control.Exception import handle  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Exception import try_  #11 (line in Coconut source)
from prelude.base.foldable import mapM  #12 (line in Coconut source)
from prelude.Network.DNS.IO import encodeQuestion  #13 (line in Coconut source)
from prelude.Network.DNS.IO import receiveVC  #13 (line in Coconut source)
from prelude.Network.DNS.IO import send  #13 (line in Coconut source)
from prelude.Network.DNS.IO import sendVC  #13 (line in Coconut source)
from prelude.Network.DNS.Resolver import Resolver  #14 (line in Coconut source)
from prelude.Network.DNS.Types import AXFR  #15 (line in Coconut source)
from prelude.Network.DNS.Types import DecodeError  #15 (line in Coconut source)
from prelude.Network.DNS.Types import DNSError  #15 (line in Coconut source)
from prelude.Network.DNS.Types import DNSMessage  #15 (line in Coconut source)
from prelude.Network.DNS.Types import Domain  #15 (line in Coconut source)
from prelude.Network.DNS.Types import FlagClear  #15 (line in Coconut source)
from prelude.Network.DNS.Types import FormatErr  #15 (line in Coconut source)
from prelude.Network.DNS.Types import Identifier  #15 (line in Coconut source)
from prelude.Network.DNS.Types import IllegalDomain  #15 (line in Coconut source)
from prelude.Network.DNS.Types import InvalidAXFRLookup  #15 (line in Coconut source)
from prelude.Network.DNS.Types import NetworkFailure  #15 (line in Coconut source)
from prelude.Network.DNS.Types import NoEDNS  #15 (line in Coconut source)
from prelude.Network.DNS.Types import QueryControls  #15 (line in Coconut source)
from prelude.Network.DNS.Types import Question  #15 (line in Coconut source)
from prelude.Network.DNS.Types import QuestionMismatch  #15 (line in Coconut source)
from prelude.Network.DNS.Types import RetryLimitExceeded  #15 (line in Coconut source)
from prelude.Network.DNS.Types import SequenceNumberMismatch  #15 (line in Coconut source)
from prelude.Network.DNS.Types import TimeoutExpired  #15 (line in Coconut source)
from prelude.Network.DNS.Types import TYPE  #15 (line in Coconut source)
from prelude.Network.DNS.Types import ednsEnabled  #15 (line in Coconut source)
from prelude.Network.Socket.Info import AddrInfo  #37 (line in Coconut source)
from prelude.Network.Socket.Syscall import close  #38 (line in Coconut source)
from prelude.Network.Socket.Syscall import connect  #38 (line in Coconut source)
from prelude.Network.Socket.Syscall import socket  #38 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #39 (line in Coconut source)
from prelude.Network.Socket.Types import Stream  #39 (line in Coconut source)
from prelude.Network.Socket.Types import defaultProtocol  #39 (line in Coconut source)
from prelude.System.Timeout import timeout  #40 (line in Coconut source)


class _TCPFallback(Exception):  #43 (line in Coconut source)
    """The answer was cut off."""  #44 (line in Coconut source)


class _Asking(_coconut.NamedTuple("_Asking", [("q", 'Question'), ("number", 'IO[Identifier]'), ("timeout", 'int'), ("retry", 'int'), ("receive", '_coconut.typing.Callable[[Socket], IO[DNSMessage]]')])):  #47 (line in Coconut source)
    """What's the same for every server that's asked."""  #54 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('q', 'number', 'timeout', 'retry', 'receive')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        q: Question  #47 (line in Coconut source)
        number: IO[Identifier]  #47 (line in Coconut source)
        timeout: int  #47 (line in Coconut source)
        retry: int  #47 (line in Coconut source)
        receive: _coconut.typing.Callable[[Socket], IO[DNSMessage]]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (q, number, timeout, retry, receive,) = _coconut.data_field_getters(5)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('q', 'number', 'timeout', 'retry', 'receive'))  #47 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def resolve(  #57 (line in Coconut source)
    resolver: Resolver,  #58 (line in Coconut source)
    dom: Domain,  #59 (line in Coconut source)
    tp: TYPE,  #60 (line in Coconut source)
    ctls: QueryControls,  #61 (line in Coconut source)
    receive: _coconut.typing.Callable[[Socket], IO[DNSMessage]]  #62 (line in Coconut source)
    ) -> IO[Either[DNSError, DNSMessage]]:  #63 (line in Coconut source)
    """
    resolve :: Resolver -> Domain -> TYPE -> QueryControls -> (Socket -> IO DNSMessage) -> IO (Either DNSError DNSMessage)
    -- receive is for UDP: it gets each message
    """  #67 (line in Coconut source)
    if _is_illegal(dom):  #68 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Left(IllegalDomain()))  #69 (line in Coconut source)
    if tp == AXFR:  #70 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Left(InvalidAXFRLookup()))  #71 (line in Coconut source)
    conf = resolver.resolvseed.resolvconf  #72 (line in Coconut source)
    asking = _Asking(  #73 (line in Coconut source)
        Question(dom if dom.endswith(".") else dom + ".", tp),  #74 (line in Coconut source)
        resolver.genIds,  #75 (line in Coconut source)
        conf.resolvTimeout,  #76 (line in Coconut source)
        conf.resolvRetry,  #77 (line in Coconut source)
        receive)  #78 (line in Coconut source)
    answers = [  #80 (line in Coconut source)
        _ask(asking, server, ctls.__mappend__(conf.resolvQueryControls))  #81 (line in Coconut source)
        for server in resolver.resolvseed.nameservers]  #82 (line in Coconut source)
    if (conf.resolvConcurrent and len(answers) > 1):  #85 (line in Coconut source)
        return _coconut_tail_call_of(_first_of_all)(answers)  #84 (line in Coconut source)
    return _coconut_tail_call_of(_first_right)(answers)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolve)  #57 (line in Coconut source)


def _is_illegal(dom: Domain) -> bool:  #89 (line in Coconut source)
    return (not dom  #90 (line in Coconut source)
        or len(dom) > (254 if dom.endswith(".") else 253)  #91 (line in Coconut source)
        or "." not in dom  #92 (line in Coconut source)
        or ":" in dom  #93 (line in Coconut source)
        or "/" in dom  #94 (line in Coconut source)
        or any((len(label) > 63 for label in dom.split("."))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_illegal)  #89 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    _Answer = _coconut.TypeAliasType("_Answer", 'Either[DNSError, DNSMessage]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _Answer = _coconut_type_alias('_Answer', 'Either[DNSError, DNSMessage]', _coconut.globals())  #99 (line in Coconut source)



@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _first_right(answers: _coconut.typing.Sequence[IO[_Answer]]) -> IO[_Answer]:  #103 (line in Coconut source)
    """The first answer that there is, or how the last server failed."""  #104 (line in Coconut source)
    answer = await answers[0]  #105 (line in Coconut source)
    return (  #106 (line in Coconut source)
        IO.__pure__(answer)  #107 (line in Coconut source)
        if (isinstance)(answer, Right) or len(answers) == 1  #108 (line in Coconut source)
        else _first_right(answers[1:]))  #109 (line in Coconut source)



@do  #113 (line in Coconut source)
@_coconut_lazy_annotated  #114 (line in Coconut source)
async def _first_of_all(answers: _coconut.typing.Sequence[IO[_Answer]]) -> IO[_Answer]:  #114 (line in Coconut source)
    """Whatever the fastest server says."""  #115 (line in Coconut source)
    asyncs = await mapM(async_, answers)  #116 (line in Coconut source)
    return waitAnyCancel(asyncs).__fmap__(_coconut.operator.itemgetter((1)))  #117 (line in Coconut source)



@_coconut_tco  #120 (line in Coconut source)
def _ask(asking: _Asking, server: AddrInfo, ctls: QueryControls) -> IO[_Answer]:  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _coconut_lambda_0(_: _TCPFallback):  #123 (line in Coconut source)
        return _coconut_tail_call_of(_over_tcp)(asking, server, ctls)  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #121 (line in Coconut source)
            lambda: {"_TCPFallback": lambda: _TCPFallback})  #123 (line in Coconut source)



    return _coconut_tail_call_of(try_)(  #121 (line in Coconut source)
        (catch)  #122 (line in Coconut source)
        (  #121 (line in Coconut source)
        _over_udp(asking, server, ctls), (_coconut_lambda_0)),  #122 (line in Coconut source)
        DNSError)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #120 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def _reporting(server: AddrInfo, protocol: str, io: IO[_coconut_typevar_R_0]) -> IO[_coconut_typevar_R_0]:  #129 (line in Coconut source)
    """io, whose IOErrors are NetworkFailures that say where they happened."""  #130 (line in Coconut source)
    _coconut_where_place_0 = f"{protocol}@{server.addrAddress!r}"  #139 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def _coconut_lambda_1(err: OSError):  #133 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(  #133 (line in Coconut source)
                    NetworkFailure(annotateIOError(err, _coconut_where_place_0, nothing, nothing)))  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #131 (line in Coconut source)
            lambda: {"OSError": lambda: OSError})  #133 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_1),  #131 (line in Coconut source)
        io)  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reporting)  #129 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _without_edns(res: DNSMessage, ctls: QueryControls) -> Maybe[QueryControls]:  #142 (line in Coconut source)
    """What to ask instead, if the server seems too old to know EDNS."""  #143 (line in Coconut source)
    plain = ednsEnabled(FlagClear()).__mappend__(ctls)  #144 (line in Coconut source)
    if res.header.flags.rcode == FormatErr and (isinstance)(res.ednsHeader, NoEDNS) and plain != ctls:  #147 (line in Coconut source)
        return _coconut_tail_call_of(Just)(plain)  #146 (line in Coconut source)
    return nothing  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_edns)  #142 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _mismatch(q: Question, number: Identifier, res: DNSMessage) -> Maybe[DNSError]:  #154 (line in Coconut source)
    """Why something isn't the answer to a question, if it isn't."""  #155 (line in Coconut source)
    if res.header.identifier != number:  #156 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SequenceNumberMismatch())  #157 (line in Coconut source)
    if (res.  #156 (line in Coconut source)
        question == [q,] or not res.question and res.header.flags.rcode == FormatErr):  #159 (line in Coconut source)
        return nothing  #160 (line in Coconut source)
    return _coconut_tail_call_of(Just)(QuestionMismatch())  #156 (line in Coconut source)


# UDP:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #154 (line in Coconut source)


@do  #166 (line in Coconut source)
@_coconut_lazy_annotated  #167 (line in Coconut source)
async def _over_udp(  #167 (line in Coconut source)
    asking: _Asking,  #168 (line in Coconut source)
    server: AddrInfo,  #169 (line in Coconut source)
    ctls: QueryControls  #170 (line in Coconut source)
    ) -> IO[DNSMessage]:  #171 (line in Coconut source)
    number = await asking.number  #172 (line in Coconut source)
    return _reporting(  #173 (line in Coconut source)
        server,  #174 (line in Coconut source)
        "udp",  #175 (line in Coconut source)
        bracket(  #176 (line in Coconut source)
            _open_udp(server),  #177 (line in Coconut source)
            close,  #178 (line in Coconut source)
            _coconut_partial(_ask_again, asking, number, ctls, asking.retry)))  #179 (line in Coconut source)



@do  #184 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
async def _open_udp(server: AddrInfo) -> IO[Socket]:  #185 (line in Coconut source)
    sock = await socket(server.addrFamily, server.addrSocketType, server.addrProtocol)  #186 (line in Coconut source)
    return connect(sock, server.addrAddress).__fmap__(lambda _: sock)  #187 (line in Coconut source)



@do  #190 (line in Coconut source)
@_coconut_lazy_annotated  #191 (line in Coconut source)
async def _ask_again(  #191 (line in Coconut source)
    asking: _Asking,  #192 (line in Coconut source)
    number: Identifier,  #193 (line in Coconut source)
    ctls: QueryControls,  #194 (line in Coconut source)
    tries: int,  #195 (line in Coconut source)
    sock: Socket  #196 (line in Coconut source)
    ) -> IO[DNSMessage]:  #197 (line in Coconut source)
    if tries == 0:  #198 (line in Coconut source)
        return throwIO(RetryLimitExceeded())  #199 (line in Coconut source)
    asked = send(sock, encodeQuestion(number, asking.q, ctls))  #200 (line in Coconut source)
    answer = await timeout(  #201 (line in Coconut source)
        asking.timeout, asked.__bind__(lambda _: _wait(asking, number, sock)))  #202 (line in Coconut source)
    if (isinstance)(answer, Nothing):  #204 (line in Coconut source)
        return _ask_again(asking, number, ctls, tries - 1, sock)  #205 (line in Coconut source)
    res = answer.x  #206 (line in Coconut source)
    return (  #207 (line in Coconut source)
        throwIO(_TCPFallback())  #208 (line in Coconut source)
        if res.header.flags.trunCation  #209 (line in Coconut source)
        else maybe(  #210 (line in Coconut source)
            IO.__pure__(res),  #211 (line in Coconut source)
            lambda plain: _ask_again(asking, number, plain, tries, sock),  #212 (line in Coconut source)
            _without_edns(res, ctls)))  #213 (line in Coconut source)



@do  #218 (line in Coconut source)
@_coconut_lazy_annotated  #219 (line in Coconut source)
async def _wait(asking: _Asking, number: Identifier, sock: Socket) -> IO[DNSMessage]:  #219 (line in Coconut source)
    """The answer, however much else arrives before it."""  #220 (line in Coconut source)
    res = await try_(asking.receive(sock), DecodeError)  #221 (line in Coconut source)
    return (  #222 (line in Coconut source)
        IO.__pure__(res.x)  #223 (line in Coconut source)
        if (isinstance)(res, Right) and  #224 (line in Coconut source)
        (isinstance)(_mismatch(asking.q, number, res.x), Nothing)  #225 (line in Coconut source)
        else _wait(asking, number, sock))  #226 (line in Coconut source)


# TCP:



@do  #233 (line in Coconut source)
@_coconut_lazy_annotated  #234 (line in Coconut source)
async def _over_tcp(  #234 (line in Coconut source)
    asking: _Asking,  #235 (line in Coconut source)
    server: AddrInfo,  #236 (line in Coconut source)
    ctls: QueryControls  #237 (line in Coconut source)
    ) -> IO[DNSMessage]:  #238 (line in Coconut source)
    res = await _reporting(server, "tcp", _ask_once(asking, server, ctls))  #239 (line in Coconut source)
    return maybe(  #240 (line in Coconut source)
        IO.__pure__(res),  #241 (line in Coconut source)
        lambda plain: _reporting(server, "tcp", _ask_once(asking, server, plain)),  #242 (line in Coconut source)
        _without_edns(res, ctls))  #243 (line in Coconut source)



@_coconut_tco  #247 (line in Coconut source)
def _ask_once(  #247 (line in Coconut source)
    asking: _Asking,  #248 (line in Coconut source)
    server: AddrInfo,  #249 (line in Coconut source)
    ctls: QueryControls  #250 (line in Coconut source)
    ) -> IO[DNSMessage]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #251 (line in Coconut source)
        socket(server.addrFamily, Stream, defaultProtocol),  #252 (line in Coconut source)
        close,  #253 (line in Coconut source)
        _coconut_partial(_ask_on, asking, server, ctls))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask_once)  #247 (line in Coconut source)


@do  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
async def _ask_on(  #259 (line in Coconut source)
    asking: _Asking,  #260 (line in Coconut source)
    server: AddrInfo,  #261 (line in Coconut source)
    ctls: QueryControls,  #262 (line in Coconut source)
    sock: Socket  #263 (line in Coconut source)
    ) -> IO[DNSMessage]:  #264 (line in Coconut source)
    number = await asking.number  #265 (line in Coconut source)
    raw = encodeQuestion(number, asking.q, ctls)  #266 (line in Coconut source)
    asked = connect(sock, server.addrAddress).__bind__(lambda _: sendVC(sock, raw))  #267 (line in Coconut source)
    answer = await timeout(asking.timeout, asked.__bind__(lambda _: receiveVC(sock)))  #268 (line in Coconut source)
    return throwIO(TimeoutExpired()) if (isinstance)(answer, Nothing) else maybe(  #269 (line in Coconut source)
        IO.__pure__(answer.x), throwIO, _mismatch(asking.q, number, answer.x))  #270 (line in Coconut source)



__all__ = [  #274 (line in Coconut source)
    "resolve",]  #275 (line in Coconut source)
