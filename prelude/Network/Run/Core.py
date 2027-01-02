#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x490d7b65

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Run/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Run.Core (the network-run package): what Network.Run.TCP and
Network.Run.UDP share.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Control.Exception import bracketOnError  #20 (line in Coconut source)
from prelude.Control.Exception import finally_  #20 (line in Coconut source)
from prelude.Control.Exception import mask  #20 (line in Coconut source)
from prelude.Control.Exception import throwIO  #20 (line in Coconut source)
from prelude.Control.Exception import try_  #20 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #21 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #21 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #21 (line in Coconut source)
from prelude.Control.Monad.STM import check  #21 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #21 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #21 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #21 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #21 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #21 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #32 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #32 (line in Coconut source)
from prelude.Network.Socket import AddrInfoFlag  #32 (line in Coconut source)
from prelude.Network.Socket import HostName  #32 (line in Coconut source)
from prelude.Network.Socket import IPv6Only  #32 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #32 (line in Coconut source)
from prelude.Network.Socket import ServiceName  #32 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #32 (line in Coconut source)
from prelude.Network.Socket import SockOptValue  #32 (line in Coconut source)
from prelude.Network.Socket import Socket  #32 (line in Coconut source)
from prelude.Network.Socket import SocketOption  #32 (line in Coconut source)
from prelude.Network.Socket import SocketType  #32 (line in Coconut source)
from prelude.Network.Socket import acceptWith  #32 (line in Coconut source)
from prelude.Network.Socket import bind  #32 (line in Coconut source)
from prelude.Network.Socket import close  #32 (line in Coconut source)
from prelude.Network.Socket import connect  #32 (line in Coconut source)
from prelude.Network.Socket import connectWith  #32 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #32 (line in Coconut source)
from prelude.Network.Socket import isClosedSocketError  #32 (line in Coconut source)
from prelude.Network.Socket import isTransientAcceptError  #32 (line in Coconut source)
from prelude.Network.Socket import listen  #32 (line in Coconut source)
from prelude.Network.Socket import openSocket  #32 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #32 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #32 (line in Coconut source)
from prelude.System.IO.Error import isFullError  #58 (line in Coconut source)
from prelude.System.Timeout import timeout  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def resolve(  #62 (line in Coconut source)
    kind: SocketType,  #63 (line in Coconut source)
    host: Maybe[HostName],  #64 (line in Coconut source)
    service: ServiceName,  #65 (line in Coconut source)
    flags: _coconut.typing.Sequence[AddrInfoFlag],  #66 (line in Coconut source)
    select: _coconut.typing.Callable[[_coconut.typing.Sequence[AddrInfo]], AddrInfo]=_coconut.operator.itemgetter((0))  #67 (line in Coconut source)
    ) -> IO[AddrInfo]:  #68 (line in Coconut source)
    """
    resolve :: SocketType -> Maybe HostName -> ServiceName -> [AddrInfoFlag] -> (NonEmpty AddrInfo -> AddrInfo) -> IO AddrInfo
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(getAddrInfo(  #72 (line in Coconut source)
        Just(AddrInfo(flags, addrSocketType=kind)), host, Just(service)  #73 (line in Coconut source)
        ).__fmap__)(select)  #74 (line in Coconut source)


# Opening sockets:

#: [(SocketOption, SockOptValue)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolve)  #62 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    Options = _coconut.TypeAliasType("Options", '_coconut.typing.Sequence[(_coconut.typing.Tuple[SocketOption, SockOptValue])]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    Options = _coconut_type_alias('Options', '_coconut.typing.Sequence[(_coconut.typing.Tuple[SocketOption, SockOptValue])]', _coconut.globals())  #80 (line in Coconut source)



@_coconut_tco  #83 (line in Coconut source)
def _set_all(s: Socket, options: Options) -> IO[Unit]:  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(setSockOpt(s, option, x)) for [option, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #84 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_option = _coconut.unmatched  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #83 (line in Coconut source)
                option = _coconut.unmatched  #84 (line in Coconut source)
                x = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((option, x))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((option, x))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            _coconut_match_set_name_option = _coconut_match_temp_0[0]  #83 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #83 (line in Coconut source)
            if _coconut_match_kwargs:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((option, x))', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            option = _coconut_match_set_name_option  #83 (line in Coconut source)
            x = _coconut_match_set_name_x  #83 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #83 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((option, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
            return _coconut_tail_call_of(setSockOpt)(s, option, x)  #84 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #83 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(setSockOpt(s, option, x)) for [option, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), options)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #83 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def openClientSocket(info: AddrInfo) -> IO[Socket]:  #88 (line in Coconut source)
    """
    openClientSocket :: AddrInfo -> IO Socket
    -- one that's connected there
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(openClientSocketWithOptions)([], info)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocket)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def openClientSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #96 (line in Coconut source)
    """
    openClientSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    -- (openClientSocketWithOpts is the same, since options can have any type of value here)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, lambda s:  #101 (line in Coconut source)
        ((seqM)((seqM)(_set_all(s, options), connect(s, info.addrAddress)), IO.__pure__(s))))  #102 (line in Coconut source)


#: openClientSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocketWithOptions)  #96 (line in Coconut source)


openClientSocketWithOpts = openClientSocketWithOptions  #107 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def openClientSocketWith(  #110 (line in Coconut source)
    options: Options,  #111 (line in Coconut source)
    info: AddrInfo,  #112 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_0]  #113 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_0, Socket]]:  #114 (line in Coconut source)
    """
    openClientSocketWith :: [(SocketOption, SockOptValue)] -> AddrInfo -> STM g -> IO (Either g Socket)
    -- unless giveUp stops retrying before it's connected
    """  #118 (line in Coconut source)

    @do  #120 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "Either": lambda: not TYPE_CHECKING and Either, "_coconut_typevar_G_0": lambda: not TYPE_CHECKING and _coconut_typevar_G_0})  #121 (line in Coconut source)
    async def opened(s: Socket) -> IO[Either[_coconut_typevar_G_0, Socket]]:  #121 (line in Coconut source)
        await _set_all(s, options)  #122 (line in Coconut source)
        _coconut_case_match_to_0 = await connectWith(s, info.addrAddress, giveUp)  #123 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
            _coconut_match_set_name_gave = _coconut.unmatched  #124 (line in Coconut source)
            gave = _coconut.unmatched  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #124 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #124 (line in Coconut source)
                _coconut_match_set_name_gave = _coconut_match_temp_1[0]  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_0:  #124 (line in Coconut source)
            gave = _coconut_match_set_name_gave  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            await close(s)  #125 (line in Coconut source)
            return IO.__pure__(Left(gave))  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #127 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
                return IO.__pure__(Right(s))  #128 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #123 (line in Coconut source)
                    _coconut.match_already_handled()  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #123 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #123 (line in Coconut source)


    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, opened)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClientSocketWith)  #110 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def openServerSocket(info: AddrInfo) -> IO[Socket]:  #133 (line in Coconut source)
    """
    openServerSocket :: AddrInfo -> IO Socket
    -- one that has that address, which can have been in use until just now
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(openServerSocketWithOptions)([], info)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openServerSocket)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def openServerSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #141 (line in Coconut source)
    """
    openServerSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    """  #144 (line in Coconut source)

    @do  #146 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO})  #147 (line in Coconut source)
    async def opened(s: Socket) -> IO[Socket]:  #147 (line in Coconut source)
        await setSocketOption(s, ReuseAddr, 1)  #148 (line in Coconut source)
        if info.addrFamily == AF_INET6:  #149 (line in Coconut source)
            await setSocketOption(s, IPv6Only, 1)  #150 (line in Coconut source)
        await _set_all(s, options)  #151 (line in Coconut source)
        await bind(s, info.addrAddress)  #152 (line in Coconut source)
        return IO.__pure__(s)  #153 (line in Coconut source)


    return _coconut_tail_call_of(bracketOnError)(openSocket(info), close, opened)  #155 (line in Coconut source)


#: openServerSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openServerSocketWithOptions)  #141 (line in Coconut source)


openServerSocketWithOpts = openServerSocketWithOptions  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def openTCPServerSocket(info: AddrInfo) -> IO[Socket]:  #162 (line in Coconut source)
    """
    openTCPServerSocket :: AddrInfo -> IO Socket
    -- openServerSocket, for connections
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(openTCPServerSocketWithOptions)([], info)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTCPServerSocket)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def openTCPServerSocketWithOptions(options: Options, info: AddrInfo) -> IO[Socket]:  #170 (line in Coconut source)
    """
    openTCPServerSocketWithOptions :: [(SocketOption, Int)] -> AddrInfo -> IO Socket
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(openServerSocketWithOptions(options, info).__bind__)(  #174 (line in Coconut source)
        lambda s: (seqM)(listen(s, 1024), IO.__pure__(s)))  #175 (line in Coconut source)


#: openTCPServerSocketWithOpts :: [(SocketOption, SockOptValue)] -> AddrInfo -> IO Socket
if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTCPServerSocketWithOptions)  #170 (line in Coconut source)


openTCPServerSocketWithOpts = openTCPServerSocketWithOptions  #180 (line in Coconut source)


# Servers:


class ServerSettings(_coconut.NamedTuple("ServerSettings", [("settingsOnException", '_coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]'), ("settingsClose", '_coconut.typing.Callable[[Socket], IO[T.Any]]'), ("settingsAcceptRetryDelay", 'int'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]')])):  #186 (line in Coconut source)
    """
    data ServerSettings = ServerSettings
        {settingsOnException :: Maybe SockAddr -> SomeException -> IO (), settingsClose :: Socket -> IO (),
         settingsAcceptRetryDelay :: Int, settingsInstallShutdownHandler :: IO () -> IO (), settingsGracefulShutdownTimeout :: Maybe Int}
    -- what's done with the exceptions that end connections, how their
    --  sockets are closed, how many microseconds to wait when there are too
    --  many open files, what's given an action that stops the server, and how
    --  many seconds its connections then have to end
    """  #203 (line in Coconut source)


    #: defaultServerSettings :: ServerSettings
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('settingsOnException', 'settingsClose', 'settingsAcceptRetryDelay', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout')  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]  #186 (line in Coconut source)
        settingsClose: _coconut.typing.Callable[[Socket], IO[T.Any]]  #186 (line in Coconut source)
        settingsAcceptRetryDelay: int  #186 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #186 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsOnException, settingsClose, settingsAcceptRetryDelay, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout,) = _coconut.data_field_getters(5)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    def __new__(cls,  #186 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[  #187 (line in Coconut source)
            T.Any]]=  #188 (line in Coconut source)
        lambda peer, err: IO.__pure__(()),  #189 (line in Coconut source)
        settingsClose: _coconut.typing.Callable[[Socket], IO[T.Any]]=close,  #190 (line in Coconut source)
        settingsAcceptRetryDelay: int=100000,  #191 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=lambda stop: IO.__pure__(()),  #192 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing):  #193 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsOnException, settingsClose, settingsAcceptRetryDelay, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #186 (line in Coconut source)
        _field_defaults = {"settingsOnException": __new__.__defaults__[0], "settingsClose": __new__.__defaults__[1], "settingsAcceptRetryDelay": __new__.__defaults__[2], "settingsInstallShutdownHandler": __new__.__defaults__[3], "settingsGracefulShutdownTimeout": __new__.__defaults__[4]}  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsOnException', 'settingsClose', 'settingsAcceptRetryDelay', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout'))  #186 (line in Coconut source)

defaultServerSettings: ServerSettings = ServerSettings()  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


class Connections(_coconut.NamedTuple("Connections", [("threads", 'TVar[frozenset[ThreadId]]')])):  #210 (line in Coconut source)
    """
    -- the threads of a server's connections
    """  #213 (line in Coconut source)


    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('threads',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        threads: TVar[frozenset[ThreadId]]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (threads,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('threads',))  #210 (line in Coconut source)

newConnections: IO[Connections] = newTVarIO(frozenset()).__fmap__(Connections)  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _told(stopping: TVar[bool]) -> STM[Unit]:  #219 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(stopping).__bind__)(check)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_told)  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def stopper(settings: ServerSettings) -> IO[STM[Unit]]:  #222 (line in Coconut source)
    """What retries until the server's told to stop, by what the settings' handler was given."""  #223 (line in Coconut source)

    @do  #225 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "STM": lambda: not TYPE_CHECKING and STM, "Unit": lambda: not TYPE_CHECKING and Unit})  #226 (line in Coconut source)
    async def made() -> IO[STM[Unit]]:  #226 (line in Coconut source)
        stopping = await newTVarIO(False)  #227 (line in Coconut source)
        await settings.settingsInstallShutdownHandler(  #228 (line in Coconut source)
            atomically(writeTVar(stopping, True)))  #229 (line in Coconut source)
        return IO.__pure__(_told(stopping))  #231 (line in Coconut source)


    return _coconut_tail_call_of(made)()  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopper)  #222 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def stopConnectionsAfter(  #236 (line in Coconut source)
    settings: ServerSettings,  #237 (line in Coconut source)
    conns: Connections,  #238 (line in Coconut source)
    action: IO[_coconut_typevar_A_0]  #239 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #240 (line in Coconut source)
    """
    The action, after which the connections have a while to end, unless it
    was interrupted, and then are stopped.
    """  #244 (line in Coconut source)
    ended = atomically(readTVar(conns.threads).__bind__(lambda threads: check(not threads)))  #245 (line in Coconut source)
    _coconut_match_result_0: IO[T.Any]  #246 (line in Coconut source)
    _coconut_case_match_to_1 = settings.settingsGracefulShutdownTimeout  #246 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #247 (line in Coconut source)
        _coconut_match_set_name_seconds = _coconut.unmatched  #247 (line in Coconut source)
        seconds = _coconut.unmatched  #247 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #247 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #247 (line in Coconut source)
            _coconut_match_set_name_seconds = _coconut_match_temp_3[0]  #247 (line in Coconut source)
            _coconut_case_match_check_1 = True  #247 (line in Coconut source)
    if _coconut_case_match_check_1:  #247 (line in Coconut source)
        seconds = _coconut_match_set_name_seconds  #247 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            assert _coconut.isinstance(settings.settingsGracefulShutdownTimeout, Just)  #247 (line in Coconut source)
        _coconut_match_result_0 = timeout(seconds * 1000000, ended)  #247 (line in Coconut source)
    else:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
            assert not _coconut.isinstance(settings.settingsGracefulShutdownTimeout, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #248 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #248 (line in Coconut source)
                _coconut_case_match_check_1 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                assert _coconut.isinstance(settings.settingsGracefulShutdownTimeout, Nothing)  #248 (line in Coconut source)
            _coconut_match_result_0 = ended  #248 (line in Coconut source)

        else:  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #246 (line in Coconut source)
                    _coconut.match_already_handled()  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #246 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #246 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #246 (line in Coconut source)
                raise _coconut_MatchError('waiting: IO[T.Any] = match settings.settingsGracefulShutdownTimeout:', _coconut_case_match_to_1)  #246 (line in Coconut source)

    waiting: IO[T.Any] = _coconut_match_result_0  #246 (line in Coconut source)

    @_coconut_tco  #250 (line in Coconut source)
    def restored(restore: _coconut.typing.Callable[[IO], IO]) -> IO[_coconut_typevar_A_0]:  #250 (line in Coconut source)
        return _coconut_tail_call_of(try_(restore(action), BaseException).__bind__)(  #251 (line in Coconut source)
            lambda result: _after(restore, conns, waiting, result))  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(restored, None, lambda: {"_coconut": lambda: _coconut, "IO": lambda: IO, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #250 (line in Coconut source)


    return _coconut_tail_call_of(mask)(restored)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopConnectionsAfter)  #236 (line in Coconut source)


if TYPE_CHECKING:  #258 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def _after(restore: _coconut.typing.Callable[[IO], IO], conns: Connections, waiting: IO[T.Any], result: Either[BaseException, _coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #258 (line in Coconut source)
        """Wait for connections if nothing interrupted the server, and stop those that are left."""  #258 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #258 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #258 (line in Coconut source)
                pass  #258 (line in Coconut source)
            else:  #258 (line in Coconut source)
                _coconut.match_must_be_total(result)  #258 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #270 (line in Coconut source)
            _coconut_case_err_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #270 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_err_0, Exception):  #271 (line in Coconut source)
                return (seqM)(_stop_all(conns), throwIO(_coconut_case_err_0))  #272 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #273 (line in Coconut source)
            _coconut_case_err_1 = _coconut_sentinel  #273 (line in Coconut source)
            return ((seqM)(finally_(restore(waiting), _stop_all(conns)), throwIO(_coconut_case_err_1)))  #274 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #276 (line in Coconut source)
            x = _coconut_sentinel  #276 (line in Coconut source)
            return ((seqM)(finally_(restore(waiting), _stop_all(conns)), IO.__pure__(x)))  #277 (line in Coconut source)


        raise _coconut.NotImplementedError  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('4 restore, conns, waiting, result', {"restore": '_coconut.typing.Callable[[IO], IO]', "conns": 'Connections', "waiting": 'IO[T.Any]'})  #258 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """Wait for connections if nothing interrupted the server, and stop those that are left."""  #258 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        if not TYPE_CHECKING:  #258 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_sentinel  #258 (line in Coconut source)
        if not _coconut_match_check_0:  #266 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("conns" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #266 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6,  #266 (line in Coconut source)
                    Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #270 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_5[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_0 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #266 (line in Coconut source)
                        _coconut_match_check_0 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #266 (line in Coconut source)
                err = _coconut_match_set_name_err  #266 (line in Coconut source)
                if not (_coconut.isinstance)(err, Exception):  #271 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(_stop_all(conns), throwIO(err))  #272 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut_match_check_0 = False  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("restore" not in _coconut_match_kwargs) and ("conns" not in _coconut_match_kwargs) and ("waiting" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #273 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[2]  #273 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #273 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_7 or _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #273 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_8[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #273 (line in Coconut source)
                        _coconut_match_check_0 = None  #273 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Left, 'Left', 1, ())  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #273 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #273 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #273 (line in Coconut source)
                err = _coconut_match_set_name_err  #273 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(finally_(restore(waiting), _stop_all(conns)), throwIO(err))  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("restore" not in _coconut_match_kwargs) and ("conns" not in _coconut_match_kwargs) and ("waiting" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_set_name_conns = _coconut_match_args[1]  #276 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_args[2]  #276 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #276 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_0 = True  #276 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #276 (line in Coconut source)
                        _coconut_match_check_0 = None  #276 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Right, 'Right', 1, ())  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #276 (line in Coconut source)
                conns = _coconut_match_set_name_conns  #276 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(finally_(restore(waiting), _stop_all(conns)), IO.__pure__(x))  #277 (line in Coconut source)



        if not _coconut_match_check_0:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #258 (line in Coconut source)




@_coconut_tco  #281 (line in Coconut source)
def _stop_all(conns: Connections) -> IO[Unit]:  #281 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO(conns.threads).__bind__)(  #281 (line in Coconut source)
        lambda threads: mapM_(killThread, threads))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_all)  #281 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _report(  #286 (line in Coconut source)
    settings: ServerSettings,  #287 (line in Coconut source)
    peer: Maybe[SockAddr],  #288 (line in Coconut source)
    err: BaseException  #289 (line in Coconut source)
    ) -> IO[Unit]:  #290 (line in Coconut source)
    """Tell the settings' handler of an exception, without those of its own."""  #291 (line in Coconut source)
    return _coconut_tail_call_of(try_(settings.settingsOnException(peer, err)).__fmap__)(lambda _: ())  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def forkConnection(  #295 (line in Coconut source)
    settings: ServerSettings,  #296 (line in Coconut source)
    conns: Connections,  #297 (line in Coconut source)
    shut: _coconut.typing.Callable[[Socket], IO[T.Any]],  #298 (line in Coconut source)
    s: Socket,  #299 (line in Coconut source)
    peer: SockAddr,  #300 (line in Coconut source)
    body: IO[T.Any]  #301 (line in Coconut source)
    ) -> IO[Unit]:  #302 (line in Coconut source)
    """
    Runs the body in a thread of its own, after which the socket's closed.
    Should be masked, so that the socket is always closed.
    """  #306 (line in Coconut source)

    @do  #308 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #309 (line in Coconut source)
    async def ran(unmask: _coconut.typing.Callable[[IO], IO]) -> IO[Unit]:  #309 (line in Coconut source)
        me = await myThreadId  #310 (line in Coconut source)
        _coconut_case_match_to_2 = await try_(unmask(body), BaseException)  #311 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #312 (line in Coconut source)
            err = _coconut.unmatched  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #312 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #312 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_11[0]  #312 (line in Coconut source)
                _coconut_case_match_check_2 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_2:  #312 (line in Coconut source)
            err = _coconut_match_set_name_err  #312 (line in Coconut source)
        if _coconut_case_match_check_2 and not ((_coconut.isinstance)(err, Exception)):  #312 (line in Coconut source)
            _coconut_case_match_check_2 = False  #312 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                assert (_coconut.isinstance)(err, Exception)  #312 (line in Coconut source)
            await _report(settings, Just(peer), err)  #313 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #314 (line in Coconut source)
            pass  #315 (line in Coconut source)
        await try_(finally_(shut(s), close(s)))  #316 (line in Coconut source)
        return atomically(modifyTVar(conns.threads, lambda threads: threads - {me}))  #317 (line in Coconut source)


    @do  #319 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #320 (line in Coconut source)
    async def forked() -> IO[Unit]:  #320 (line in Coconut source)
        counted = await newTVarIO(False)  #321 (line in Coconut source)
        thread = await forkIOWithUnmask(  #322 (line in Coconut source)
            lambda unmask: (seqM)(atomically(_told(counted)), ran(unmask)))  #323 (line in Coconut source)
        return atomically(  #325 (line in Coconut source)
            (seqM)(  #327 (line in Coconut source)
            modifyTVar(conns.threads, lambda threads: threads | {thread}),  #326 (line in Coconut source)
            writeTVar(counted, True)))  #327 (line in Coconut source)


    return _coconut_tail_call_of(forked)()  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkConnection)  #295 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def nextConnection(  #333 (line in Coconut source)
    settings: ServerSettings,  #334 (line in Coconut source)
    stop: STM[Unit],  #335 (line in Coconut source)
    s: Socket  #336 (line in Coconut source)
    ) -> IO[Maybe[(_coconut.typing.Tuple[Socket, SockAddr])]]:  #337 (line in Coconut source)
    """The next connection, or nothing if the server's told to stop, or its socket is closed."""  #338 (line in Coconut source)

    @do  #340 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Maybe": lambda: not TYPE_CHECKING and Maybe, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #341 (line in Coconut source)
    async def tried() -> IO[Maybe[(_coconut.typing.Tuple[Socket, SockAddr])]]:  #341 (line in Coconut source)
        _coconut_case_match_to_3 = await try_(acceptWith(s, stop), OSError)  #342 (line in Coconut source)
        if not TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_temp_13 = _coconut_sentinel  #343 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #343 (line in Coconut source)
        if not TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #343 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #343 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #343 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #343 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12[0]  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #343 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #343 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #343 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #343 (line in Coconut source)
            return IO.__pure__(nothing)  #344 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #345 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #345 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #345 (line in Coconut source)
                    found = _coconut.unmatched  #345 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #345 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #345 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #345 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #345 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #345 (line in Coconut source)
                                _coconut_match_set_name_found = _coconut_match_temp_18[0]  #345 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #345 (line in Coconut source)
                if _coconut_case_match_check_3:  #345 (line in Coconut source)
                    found = _coconut_match_set_name_found  #345 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #345 (line in Coconut source)
                return IO.__pure__(Just(found))  #346 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #347 (line in Coconut source)
            if not TYPE_CHECKING:  #347 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #347 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #347 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #347 (line in Coconut source)
                    err = _coconut.unmatched  #347 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #347 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #347 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_13[0]  #347 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #347 (line in Coconut source)
                if _coconut_case_match_check_3:  #347 (line in Coconut source)
                    err = _coconut_match_set_name_err  #347 (line in Coconut source)
                if _coconut_case_match_check_3 and not (isFullError(err)):  #347 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #347 (line in Coconut source)
                    if not TYPE_CHECKING:  #347 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #347 (line in Coconut source)
            # (which can be over soon)
            if _coconut_case_match_check_3 is True:  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    assert isFullError(err)  #347 (line in Coconut source)

                await _report(settings, nothing, err)  #349 (line in Coconut source)
                await threadDelay(settings.settingsAcceptRetryDelay)  #350 (line in Coconut source)
                return tried()  #351 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #352 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #352 (line in Coconut source)
                if TYPE_CHECKING:  #352 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #352 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #352 (line in Coconut source)
                    err = _coconut.unmatched  #352 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #352 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #352 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #352 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_19[0]  #352 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #352 (line in Coconut source)
                if _coconut_case_match_check_3:  #352 (line in Coconut source)
                    err = _coconut_match_set_name_err  #352 (line in Coconut source)
                if _coconut_case_match_check_3 and not (isTransientAcceptError(err)):  #352 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #352 (line in Coconut source)
                    if not TYPE_CHECKING:  #352 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #352 (line in Coconut source)

            if _coconut_case_match_check_3 is True:  #352 (line in Coconut source)
                if TYPE_CHECKING:  #352 (line in Coconut source)
                    assert isTransientAcceptError(err)  #352 (line in Coconut source)
                return tried()  #353 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #354 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    err = _coconut_sentinel  #354 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #354 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #354 (line in Coconut source)
                    err = _coconut.unmatched  #354 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #354 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_20[0]  #354 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #354 (line in Coconut source)
                if _coconut_case_match_check_3:  #354 (line in Coconut source)
                    err = _coconut_match_set_name_err  #354 (line in Coconut source)
                if _coconut_case_match_check_3 and not (isClosedSocketError(err)):  #354 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #354 (line in Coconut source)
                    if not TYPE_CHECKING:  #354 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #354 (line in Coconut source)

            if _coconut_case_match_check_3 is True:  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    assert isClosedSocketError(err)  #354 (line in Coconut source)
                return IO.__pure__(nothing)  #355 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #356 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #356 (line in Coconut source)
                if TYPE_CHECKING:  #356 (line in Coconut source)
                    err = _coconut_sentinel  #356 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #356 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #356 (line in Coconut source)
                    err = _coconut.unmatched  #356 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #356 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #356 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_21[0]  #356 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #356 (line in Coconut source)
                if _coconut_case_match_check_3:  #356 (line in Coconut source)
                    err = _coconut_match_set_name_err  #356 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #356 (line in Coconut source)
                return throwIO(err)  #357 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                err = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #342 (line in Coconut source)
                    _coconut.match_already_handled()  #342 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #342 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #342 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_3))[0]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #342 (line in Coconut source)
                        _coconut.match_already_handled()  #342 (line in Coconut source)
                    else:  #342 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #342 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #342 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #342 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #342 (line in Coconut source)


    return _coconut_tail_call_of(tried)()  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextConnection)  #333 (line in Coconut source)


__all__ = [  #362 (line in Coconut source)
    "resolve",  #363 (line in Coconut source)
    "Options",  #364 (line in Coconut source)
    "openClientSocket",  #365 (line in Coconut source)
    "openClientSocketWithOptions",  #366 (line in Coconut source)
    "openClientSocketWithOpts",  #367 (line in Coconut source)
    "openClientSocketWith",  #368 (line in Coconut source)
    "openServerSocket",  #369 (line in Coconut source)
    "openServerSocketWithOptions",  #370 (line in Coconut source)
    "openServerSocketWithOpts",  #371 (line in Coconut source)
    "openTCPServerSocket",  #372 (line in Coconut source)
    "openTCPServerSocketWithOptions",  #373 (line in Coconut source)
    "openTCPServerSocketWithOpts",  #374 (line in Coconut source)
    "ServerSettings",  #375 (line in Coconut source)
    "defaultServerSettings",  #376 (line in Coconut source)
    "Connections",  #377 (line in Coconut source)
    "newConnections",  #378 (line in Coconut source)
    "stopper",  #379 (line in Coconut source)
    "stopConnectionsAfter",  #380 (line in Coconut source)
    "forkConnection",  #381 (line in Coconut source)
    "nextConnection"]  #382 (line in Coconut source)
