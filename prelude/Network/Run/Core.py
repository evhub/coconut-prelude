#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94d17ad9

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Network/Run/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Run.Core (the network-run package): what Network.Run.TCP and
Network.Run.UDP share.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #13 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #13 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #14 (line in Coconut source)
from prelude.Control.Exception import finally_  #14 (line in Coconut source)
from prelude.Control.Exception import mask  #14 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import check  #15 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #26 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #26 (line in Coconut source)
from prelude.Network.Socket import AddrInfoFlag  #26 (line in Coconut source)
from prelude.Network.Socket import HostName  #26 (line in Coconut source)
from prelude.Network.Socket import IPv6Only  #26 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #26 (line in Coconut source)
from prelude.Network.Socket import ServiceName  #26 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #26 (line in Coconut source)
from prelude.Network.Socket import SockOptValue  #26 (line in Coconut source)
from prelude.Network.Socket import Socket  #26 (line in Coconut source)
from prelude.Network.Socket import SocketOption  #26 (line in Coconut source)
from prelude.Network.Socket import SocketType  #26 (line in Coconut source)
from prelude.Network.Socket import acceptWith  #26 (line in Coconut source)
from prelude.Network.Socket import bind  #26 (line in Coconut source)
from prelude.Network.Socket import close  #26 (line in Coconut source)
from prelude.Network.Socket import connect  #26 (line in Coconut source)
from prelude.Network.Socket import connectWith  #26 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #26 (line in Coconut source)
from prelude.Network.Socket import isClosedSocketError  #26 (line in Coconut source)
from prelude.Network.Socket import isTransientAcceptError  #26 (line in Coconut source)
from prelude.Network.Socket import listen  #26 (line in Coconut source)
from prelude.Network.Socket import openSocket  #26 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #26 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #26 (line in Coconut source)
from prelude.System.IO.Error import isFullError  #52 (line in Coconut source)
from prelude.System.Timeout import timeout  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def resolve(  #56 (line in Coconut source)
    kind: SocketType,  #57 (line in Coconut source)
    host: Maybe[HostName],  #58 (line in Coconut source)
    service: ServiceName,  #59 (line in Coconut source)
    flags: _coconut.typing.Sequence[AddrInfoFlag],  #60 (line in Coconut source)
    select: _coconut.typing.Callable[[_coconut.typing.Sequence[AddrInfo]], AddrInfo]=_coconut.operator.itemgetter((0)),  #61 (line in Coconut source)
    ) -> IO[AddrInfo]:  #62 (line in Coconut source)
    """
    resolve :: SocketType -> Maybe HostName -> ServiceName -> [AddrInfoFlag] -> (NonEmpty AddrInfo -> AddrInfo) -> IO AddrInfo
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(getAddrInfo(Just(AddrInfo(flags, addrSocketType=kind)), host, Just(service)).__fmap__)(select)  #66 (line in Coconut source)


# Opening sockets:

#: [(SocketOption, SockOptValue)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolve)  #56 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    Options = _coconut.TypeAliasType("Options", '_coconut.typing.Sequence[(_coconut.typing.Tuple[SocketOption, SockOptValue])]')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Options = _coconut_type_alias('Options', '_coconut.typing.Sequence[(_coconut.typing.Tuple[SocketOption, SockOptValue])]', _coconut.globals())  #72 (line in Coconut source)



@_coconut_tco  #75 (line in Coconut source)
def _set_all(s: Socket, options: Options) -> IO[Unit]:  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(setSockOpt(s, option, x)) for [option, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        @_coconut_tco  #75 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #75 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
            _coconut_match_check_0 = False  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                option = _coconut_sentinel  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #75 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #75 (line in Coconut source)
                    _coconut_match_set_name_option = _coconut_match_temp_0[0]  #75 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                option = _coconut_match_set_name_option  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _set_all(s: Socket, options: Options) -> IO[Unit] = mapM_((def ((option, x)) => setSockOpt(s, option, x)), options)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            if _coconut_match_check_0 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def _set_all(s: Socket, options: Options) -> IO[Unit] = mapM_((def ((option, x)) => setSockOpt(s, option, x)), options)', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            return _coconut_tail_call_of(setSockOpt)(s, option, x)  #75 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([(setSockOpt(s, option, x)) for [option, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), options)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def openClientSocket(info: AddrInfo) -> IO[Socket]:  #78 (line in Coconut source)
    """
    openClientSocket :: AddrInfo -> IO Socket
    -- one that's connected there
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(openClientSocketWithOptions)([], info)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocket)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def openClientSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #86 (line in Coconut source)
    """
    openClientSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    -- (openClientSocketWithOpts is the same, since options can have any type of value here)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, lambda s:  #91 (line in Coconut source)
        ((seqM)((seqM)(_set_all(s, options), connect(s, info.addrAddress)), IO.__pure__(s))))  #92 (line in Coconut source)


#: openClientSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocketWithOptions)  #86 (line in Coconut source)


openClientSocketWithOpts = openClientSocketWithOptions  #97 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def openClientSocketWith(options: Options, info: AddrInfo, giveUp: STM[_coconut_typevar_G_0]) -> IO[Either[_coconut_typevar_G_0, Socket]]:  #100 (line in Coconut source)
    """
    openClientSocketWith :: [(SocketOption, SockOptValue)] -> AddrInfo -> STM g -> IO (Either g Socket)
    -- unless giveUp stops retrying before it's connected
    """  #104 (line in Coconut source)

    @do  #106 (line in Coconut source)
    async def opened(s: Socket) -> IO[Either[_coconut_typevar_G_0, Socket]]:  #107 (line in Coconut source)
        await _set_all(s, options)  #108 (line in Coconut source)
        _coconut_case_match_to_0 = await connectWith(s, info.addrAddress, giveUp)  #109 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #110 (line in Coconut source)
            _coconut_match_set_name_gave = _coconut_sentinel  #110 (line in Coconut source)
            gave = _coconut_sentinel  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #110 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_gave = _coconut_match_temp_1[0]  #110 (line in Coconut source)
                _coconut_case_match_check_0 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_0:  #110 (line in Coconut source)
            gave = _coconut_match_set_name_gave  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
            await close(s)  #111 (line in Coconut source)
            return IO.__pure__(Left(gave))  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #113 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                return IO.__pure__(Right(s))  #114 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #109 (line in Coconut source)
                    _coconut.match_already_handled()  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #109 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #109 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(opened, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO, "Either": lambda: Either, "_coconut_typevar_G_0": lambda: _coconut_typevar_G_0})  #106 (line in Coconut source)


    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, opened)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocketWith)  #100 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def openServerSocket(info: AddrInfo) -> IO[Socket]:  #119 (line in Coconut source)
    """
    openServerSocket :: AddrInfo -> IO Socket
    -- one that has that address, which can have been in use until just now
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(openServerSocketWithOptions)([], info)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openServerSocket)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def openServerSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #127 (line in Coconut source)
    """
    openServerSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    """  #130 (line in Coconut source)

    @do  #132 (line in Coconut source)
    async def opened(s: Socket) -> IO[Socket]:  #133 (line in Coconut source)
        await setSocketOption(s, ReuseAddr, 1)  #134 (line in Coconut source)
        if info.addrFamily == AF_INET6:  #135 (line in Coconut source)
            await setSocketOption(s, IPv6Only, 1)  #136 (line in Coconut source)
        await _set_all(s, options)  #137 (line in Coconut source)
        await bind(s, info.addrAddress)  #138 (line in Coconut source)
        return IO.__pure__(s)  #139 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(opened, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO})  #132 (line in Coconut source)


    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, opened)  #141 (line in Coconut source)


#: openServerSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openServerSocketWithOptions)  #127 (line in Coconut source)


openServerSocketWithOpts = openServerSocketWithOptions  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def openTCPServerSocket(info: AddrInfo) -> IO[Socket]:  #148 (line in Coconut source)
    """
    openTCPServerSocket :: AddrInfo -> IO Socket
    -- openServerSocket, for connections
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(openTCPServerSocketWithOptions)([], info)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTCPServerSocket)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def openTCPServerSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #156 (line in Coconut source)
    """
    openTCPServerSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(openServerSocketWithOptions(options, info).__bind__)(lambda s: (seqM)(listen(s, 1024), IO.__pure__(s)))  #160 (line in Coconut source)


#: openTCPServerSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTCPServerSocketWithOptions)  #156 (line in Coconut source)


openTCPServerSocketWithOpts = openTCPServerSocketWithOptions  #164 (line in Coconut source)


# Servers:


class ServerSettings(_coconut.typing.NamedTuple("ServerSettings", [("settingsOnException", '_coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]'), ("settingsClose", '_coconut.typing.Callable[[Socket], IO[T.Any]]'), ("settingsAcceptRetryDelay", 'int'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]')])):  #170 (line in Coconut source)
    """
    data ServerSettings = ServerSettings
        {settingsOnException :: Maybe SockAddr -> SomeException -> IO (), settingsClose :: Socket -> IO (),
         settingsAcceptRetryDelay :: Int, settingsInstallShutdownHandler :: IO () -> IO (), settingsGracefulShutdownTimeout :: Maybe Int}
    -- what's done with the exceptions that end connections, how their
    --  sockets are closed, how many microseconds to wait when there are too
    --  many open files, what's given an action that stops the server, and how
    --  many seconds its connections then have to end
    """  #185 (line in Coconut source)


#: defaultServerSettings :: ServerSettings
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('settingsOnException', 'settingsClose', 'settingsAcceptRetryDelay', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]  #170 (line in Coconut source)
        settingsClose: _coconut.typing.Callable[[Socket], IO[T.Any]]  #170 (line in Coconut source)
        settingsAcceptRetryDelay: int  #170 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #170 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsOnException, settingsClose, settingsAcceptRetryDelay, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout,) = _coconut.data_field_getters(5)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    def __new__(cls,  #170 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]=lambda peer, err: IO.__pure__(()),  #171 (line in Coconut source)
        settingsClose: _coconut.typing.Callable[[Socket], IO[T.Any]]=close,  #172 (line in Coconut source)
        settingsAcceptRetryDelay: int=100000,  #173 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=lambda stop: IO.__pure__(()),  #174 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing):  #175 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsOnException, settingsClose, settingsAcceptRetryDelay, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #170 (line in Coconut source)
        _field_defaults = {"settingsOnException": __new__.__defaults__[0], "settingsClose": __new__.__defaults__[1], "settingsAcceptRetryDelay": __new__.__defaults__[2], "settingsInstallShutdownHandler": __new__.__defaults__[3], "settingsGracefulShutdownTimeout": __new__.__defaults__[4]}  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsOnException', 'settingsClose', 'settingsAcceptRetryDelay', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout'))  #170 (line in Coconut source)

defaultServerSettings: ServerSettings = ServerSettings()  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


class Connections(_coconut.typing.NamedTuple("Connections", [("threads", 'TVar[frozenset[ThreadId]]')])):  #192 (line in Coconut source)
    """
    -- the threads of a server's connections
    """  #195 (line in Coconut source)


    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('threads',)  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        threads: TVar[frozenset[ThreadId]]  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (threads,) = _coconut.data_field_getters(1)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('threads',))  #192 (line in Coconut source)

newConnections: IO[Connections] = newTVarIO(frozenset()).__fmap__(Connections)  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _told(stopping: TVar[bool]) -> STM[Unit]:  #201 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(stopping).__bind__)(check)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_told)  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def stopper(settings: ServerSettings) -> IO[STM[Unit]]:  #204 (line in Coconut source)
    """What retries until the server's told to stop, by what the settings' handler was given."""  #205 (line in Coconut source)

    @do  #207 (line in Coconut source)
    async def made() -> IO[STM[Unit]]:  #208 (line in Coconut source)
        stopping = await newTVarIO(False)  #209 (line in Coconut source)
        await settings.settingsInstallShutdownHandler(atomically(writeTVar(stopping, True)))  #210 (line in Coconut source)
        return IO.__pure__(_told(stopping))  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"IO": lambda: IO, "STM": lambda: STM, "Unit": lambda: Unit})  #207 (line in Coconut source)


    return _coconut_tail_call_of(made)()  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopper)  #204 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def stopConnectionsAfter(settings: ServerSettings, conns: Connections, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #216 (line in Coconut source)
    """
    The action, after which the connections have a while to end, unless it
    was interrupted, and then are stopped.
    """  #220 (line in Coconut source)
    ended = atomically(readTVar(conns.threads).__bind__(lambda threads: check(not threads)))  #221 (line in Coconut source)
    _coconut_match_result_0: IO[T.Any]  #222 (line in Coconut source)
    _coconut_case_match_to_1 = settings.settingsGracefulShutdownTimeout  #222 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #223 (line in Coconut source)
        _coconut_match_set_name_seconds = _coconut_sentinel  #223 (line in Coconut source)
        seconds = _coconut_sentinel  #223 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #223 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #223 (line in Coconut source)
            _coconut_match_set_name_seconds = _coconut_match_temp_3[0]  #223 (line in Coconut source)
            _coconut_case_match_check_1 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_1:  #223 (line in Coconut source)
        seconds = _coconut_match_set_name_seconds  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            try: assert _coconut.isinstance(settings.settingsGracefulShutdownTimeout, Just)  #223 (line in Coconut source)
            finally: pass  #223 (line in Coconut source)
        _coconut_match_result_0 = timeout(seconds * 1000000, ended)  #223 (line in Coconut source)
    else:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
            try: assert not _coconut.isinstance(settings.settingsGracefulShutdownTimeout, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #224 (line in Coconut source)
            finally: pass  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #224 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #224 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #224 (line in Coconut source)
                _coconut_case_match_check_1 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                try: assert _coconut.isinstance(settings.settingsGracefulShutdownTimeout, Nothing)  #224 (line in Coconut source)
                finally: pass  #224 (line in Coconut source)
            _coconut_match_result_0 = ended  #224 (line in Coconut source)

        else:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #222 (line in Coconut source)
                    _coconut.match_already_handled()  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #222 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #222 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
                raise _coconut_MatchError('waiting: IO[T.Any] = match settings.settingsGracefulShutdownTimeout:', _coconut_case_match_to_1)  #222 (line in Coconut source)

    waiting: IO[T.Any] = _coconut_match_result_0  #222 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def restored(restore: _coconut.typing.Callable[[IO], IO]) -> IO[_coconut_typevar_A_0]:  #226 (line in Coconut source)
        return _coconut_tail_call_of(try_(restore(action), BaseException).__bind__)(lambda result: _after(restore, conns, waiting, result))  #227 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(restored, None, lambda: {"_coconut": lambda: _coconut, "IO": lambda: IO, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #226 (line in Coconut source)


    return _coconut_tail_call_of(mask)(restored)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopConnectionsAfter)  #216 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _after(restore: _coconut.typing.Callable[[IO], IO], conns: Connections, waiting: IO[T.Any], result: Either[BaseException, _coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #232 (line in Coconut source)
        """Wait for connections if nothing interrupted the server, and stop those that are left."""  #232 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #232 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(restore: _coconut.typing.Callable[[IO], IO], conns: Connections, waiting: IO[T.Any], result: Either[BaseException, _coconut_typevar_A_1]) -> None:  #232 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #232 (line in Coconut source)
            pass  #232 (line in Coconut source)
        else:  #232 (line in Coconut source)
            _coconut.match_must_be_total(result)  #232 (line in Coconut source)

else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('4 restore, conns, waiting, result', {"restore": '_coconut.typing.Callable[[IO], IO]', "conns": 'Connections', "waiting": 'IO[T.Any]'})  #233 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """Wait for connections if nothing interrupted the server, and stop those that are left."""  #232 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #232 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_sentinel  #235 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #235 (line in Coconut source)
                conns = _coconut_sentinel  #235 (line in Coconut source)
                err = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("conns" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #235 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left):  #235 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_6[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #235 (line in Coconut source)
                err = _coconut_match_set_name_err  #235 (line in Coconut source)
                if not (isinstance)(err, Exception):  #235 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(_stop_all(conns), throwIO(err))  #235 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_1 = False  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #236 (line in Coconut source)
                restore = _coconut_sentinel  #236 (line in Coconut source)
                conns = _coconut_sentinel  #236 (line in Coconut source)
                waiting = _coconut_sentinel  #236 (line in Coconut source)
                err = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("restore" not in _coconut_match_kwargs) and ("conns" not in _coconut_match_kwargs) and ("waiting" not in _coconut_match_kwargs):  #236 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #236 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[2]  #236 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Left):  #236 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_8[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #236 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #236 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #236 (line in Coconut source)
                err = _coconut_match_set_name_err  #236 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(finally_(restore(waiting), _stop_all(conns)), throwIO(err))  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #237 (line in Coconut source)
                restore = _coconut_sentinel  #237 (line in Coconut source)
                conns = _coconut_sentinel  #237 (line in Coconut source)
                waiting = _coconut_sentinel  #237 (line in Coconut source)
                x = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("restore" not in _coconut_match_kwargs) and ("conns" not in _coconut_match_kwargs) and ("waiting" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #237 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[2]  #237 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Right):  #237 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #237 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #237 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #237 (line in Coconut source)
                x = _coconut_match_set_name_x  #237 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(finally_(restore(waiting), _stop_all(conns)), IO.__pure__(x))  #237 (line in Coconut source)



        if _coconut_match_check_1 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after[A]:', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def _stop_all(conns: Connections) -> IO[Unit]:  #240 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO(conns.threads).__bind__)(  #240 (line in Coconut source)
        lambda threads: mapM_(killThread, threads))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_all)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _report(settings: ServerSettings, peer: Maybe[SockAddr], err: BaseException) -> IO[Unit]:  #245 (line in Coconut source)
    """Tell the settings' handler of an exception, without those of its own."""  #246 (line in Coconut source)
    return _coconut_tail_call_of(try_(settings.settingsOnException(peer, err)).__fmap__)(lambda _: ())  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #245 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def forkConnection(  #250 (line in Coconut source)
    settings: ServerSettings,  #251 (line in Coconut source)
    conns: Connections,  #252 (line in Coconut source)
    shut: _coconut.typing.Callable[[Socket], IO[T.Any]],  #253 (line in Coconut source)
    s: Socket,  #254 (line in Coconut source)
    peer: SockAddr,  #255 (line in Coconut source)
    body: IO[T.Any],  #256 (line in Coconut source)
    ) -> IO[Unit]:  #257 (line in Coconut source)
    """
    Runs the body in a thread of its own, after which the socket's closed.
    Should be masked, so that the socket is always closed.
    """  #261 (line in Coconut source)

    @do  #263 (line in Coconut source)
    async def ran(unmask: _coconut.typing.Callable[[IO], IO]) -> IO[Unit]:  #264 (line in Coconut source)
        me = await myThreadId  #265 (line in Coconut source)
        _coconut_case_match_to_2 = await try_(unmask(body), BaseException)  #266 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #267 (line in Coconut source)
            err = _coconut_sentinel  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #267 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #267 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_11[0]  #267 (line in Coconut source)
                _coconut_case_match_check_2 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_2:  #267 (line in Coconut source)
            err = _coconut_match_set_name_err  #267 (line in Coconut source)
        if _coconut_case_match_check_2 and not ((isinstance)(err, Exception)):  #267 (line in Coconut source)
            _coconut_case_match_check_2 = False  #267 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                assert (isinstance)(err, Exception)  #267 (line in Coconut source)
            await _report(settings, Just(peer), err)  #268 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
            pass  #270 (line in Coconut source)
        await try_(finally_(shut(s), close(s)))  #271 (line in Coconut source)
        return atomically(modifyTVar(conns.threads, lambda threads: threads - {me}))  #272 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ran, None, lambda: {"_coconut": lambda: _coconut, "IO": lambda: IO, "Unit": lambda: Unit})  #263 (line in Coconut source)


    @do  #274 (line in Coconut source)
    async def forked() -> IO[Unit]:  #275 (line in Coconut source)
        counted = await newTVarIO(False)  #276 (line in Coconut source)
        thread = await forkIOWithUnmask(lambda unmask: (seqM)(atomically(_told(counted)), ran(unmask)))  #277 (line in Coconut source)
        return atomically((seqM)(modifyTVar(conns.threads, lambda threads: threads | {thread}), writeTVar(counted, True)))  #278 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(forked, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #274 (line in Coconut source)


    return _coconut_tail_call_of(forked)()  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkConnection)  #250 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def nextConnection(settings: ServerSettings, stop: STM[Unit], s: Socket) -> IO[Maybe[(_coconut.typing.Tuple[Socket, SockAddr])]]:  #283 (line in Coconut source)
    """The next connection, or nothing if the server's told to stop, or its socket is closed."""  #284 (line in Coconut source)

    @do  #286 (line in Coconut source)
    async def tried() -> IO[Maybe[(_coconut.typing.Tuple[Socket, SockAddr])]]:  #287 (line in Coconut source)
        _coconut_case_match_to_3 = await try_(acceptWith(s, stop), OSError)  #288 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Right):  #289 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #289 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left):  #289 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #289 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #289 (line in Coconut source)
            return IO.__pure__(nothing)  #290 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #291 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #291 (line in Coconut source)
                found = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Right):  #291 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #291 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #291 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Right):  #291 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #291 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_17[0]  #291 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #291 (line in Coconut source)
            if _coconut_case_match_check_3:  #291 (line in Coconut source)
                found = _coconut_match_set_name_found  #291 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #291 (line in Coconut source)
                return IO.__pure__(Just(found))  #292 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #293 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #293 (line in Coconut source)
                err = _coconut_sentinel  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #293 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #293 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_18[0]  #293 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #293 (line in Coconut source)
            if _coconut_case_match_check_3:  #293 (line in Coconut source)
                err = _coconut_match_set_name_err  #293 (line in Coconut source)
            if _coconut_case_match_check_3 and not (isFullError(err)):  #293 (line in Coconut source)
                _coconut_case_match_check_3 = False  #293 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #293 (line in Coconut source)
                if TYPE_CHECKING:  #293 (line in Coconut source)
                    assert isFullError(err)  #293 (line in Coconut source)
                await _report(settings, nothing, err)  #295 (line in Coconut source)
                await threadDelay(settings.settingsAcceptRetryDelay)  #296 (line in Coconut source)
                return tried()  #297 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #298 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #298 (line in Coconut source)
                err = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #298 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #298 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_19[0]  #298 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #298 (line in Coconut source)
            if _coconut_case_match_check_3:  #298 (line in Coconut source)
                err = _coconut_match_set_name_err  #298 (line in Coconut source)
            if _coconut_case_match_check_3 and not (isTransientAcceptError(err)):  #298 (line in Coconut source)
                _coconut_case_match_check_3 = False  #298 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #298 (line in Coconut source)
                if TYPE_CHECKING:  #298 (line in Coconut source)
                    assert isTransientAcceptError(err)  #298 (line in Coconut source)
                return tried()  #299 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #300 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #300 (line in Coconut source)
                err = _coconut_sentinel  #300 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #300 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #300 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_20[0]  #300 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #300 (line in Coconut source)
            if _coconut_case_match_check_3:  #300 (line in Coconut source)
                err = _coconut_match_set_name_err  #300 (line in Coconut source)
            if _coconut_case_match_check_3 and not (isClosedSocketError(err)):  #300 (line in Coconut source)
                _coconut_case_match_check_3 = False  #300 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #300 (line in Coconut source)
                if TYPE_CHECKING:  #300 (line in Coconut source)
                    assert isClosedSocketError(err)  #300 (line in Coconut source)
                return IO.__pure__(nothing)  #301 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #302 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #302 (line in Coconut source)
                err = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #302 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #302 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_21[0]  #302 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #302 (line in Coconut source)
            if _coconut_case_match_check_3:  #302 (line in Coconut source)
                err = _coconut_match_set_name_err  #302 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #302 (line in Coconut source)
                return throwIO(err)  #303 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #288 (line in Coconut source)
                    _coconut.match_already_handled()  #288 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #288 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #288 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_3)[0]  #288 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #288 (line in Coconut source)
                        _coconut.match_already_handled()  #288 (line in Coconut source)
                    else:  #288 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #288 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #288 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #288 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tried, None, lambda: {"IO": lambda: IO, "Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "Socket": lambda: Socket, "SockAddr": lambda: SockAddr})  #286 (line in Coconut source)


    return _coconut_tail_call_of(tried)()  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextConnection)  #283 (line in Coconut source)


__all__ = [  #308 (line in Coconut source)
    "resolve",  #309 (line in Coconut source)
    "Options",  #310 (line in Coconut source)
    "openClientSocket",  #311 (line in Coconut source)
    "openClientSocketWithOptions",  #312 (line in Coconut source)
    "openClientSocketWithOpts",  #313 (line in Coconut source)
    "openClientSocketWith",  #314 (line in Coconut source)
    "openServerSocket",  #315 (line in Coconut source)
    "openServerSocketWithOptions",  #316 (line in Coconut source)
    "openServerSocketWithOpts",  #317 (line in Coconut source)
    "openTCPServerSocket",  #318 (line in Coconut source)
    "openTCPServerSocketWithOptions",  #319 (line in Coconut source)
    "openTCPServerSocketWithOpts",  #320 (line in Coconut source)
    "ServerSettings",  #321 (line in Coconut source)
    "defaultServerSettings",  #322 (line in Coconut source)
    "Connections",  #323 (line in Coconut source)
    "newConnections",  #324 (line in Coconut source)
    "stopper",  #325 (line in Coconut source)
    "stopConnectionsAfter",  #326 (line in Coconut source)
    "forkConnection",  #327 (line in Coconut source)
    "nextConnection"]  #328 (line in Coconut source)
