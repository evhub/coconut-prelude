#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd0e2b90

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Server/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Server.Run (the grapesy package): running servers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatchSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #13 (line in Coconut source)
from prelude.Control.Exception import bracket  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #17 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #17 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #17 (line in Coconut source)
from prelude.Network.GRPC.Common.HTTP2Settings import HTTP2Settings  #18 (line in Coconut source)
from prelude.Network.GRPC.Common.HTTP2Settings import defaultHTTP2Settings  #18 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import ServerParams  #21 (line in Coconut source)
from prelude.Network.GRPC.Server.Handler import RpcHandler  #22 (line in Coconut source)
from prelude.Network.GRPC.Server.Handler import mkGrpcServer  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Server  #23 (line in Coconut source)
import prelude.Network.HTTP2.TLS.Server as _TLS  #24 (line in Coconut source)
from prelude.Network.Run.TCP import openTCPServerSocket  #25 (line in Coconut source)
from prelude.Network.Run.TCP import resolve  #25 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #26 (line in Coconut source)
from prelude.Network.Socket import HostName  #26 (line in Coconut source)
from prelude.Network.Socket import Socket  #26 (line in Coconut source)
from prelude.Network.Socket import Stream  #26 (line in Coconut source)
from prelude.Network.Socket import close  #26 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #26 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #29 (line in Coconut source)


class InsecureConfig(_coconut.NamedTuple("InsecureConfig", [("insecureHost", 'Maybe[HostName]'), ("insecurePort", 'int')])):  #32 (line in Coconut source)
    """
    data InsecureConfig = InsecureConfig {insecureHost :: Maybe HostName, insecurePort :: PortNumber}
    -- (a port of 0 is any that's free, which getServerPort says)
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('insecureHost', 'insecurePort')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        insecureHost: Maybe[HostName]  #32 (line in Coconut source)
        insecurePort: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (insecureHost, insecurePort,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls, insecureHost: Maybe[HostName]=nothing, insecurePort: int=50051):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (insecureHost, insecurePort))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #32 (line in Coconut source)
        _field_defaults = {"insecureHost": __new__.__defaults__[0], "insecurePort": __new__.__defaults__[1]}  #32 (line in Coconut source)
    __record_syntax__ = True  #37 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('insecureHost', 'insecurePort'))  #37 (line in Coconut source)

# (and any certificates between it and one that's trusted, after it)
class SecureConfig(_coconut.NamedTuple("SecureConfig", [("secureHost", 'HostName'), ("securePort", 'int'), ("securePubCert", 'str'), ("securePrivKey", 'str')])):  #40 (line in Coconut source)
    """
    data SecureConfig = SecureConfig {
        secureHost :: HostName,
        securePort :: PortNumber,
        securePubCert :: FilePath,
        securePrivKey :: FilePath
    }
    """  #54 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('secureHost', 'securePort', 'securePubCert', 'securePrivKey')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        secureHost: HostName  #40 (line in Coconut source)
        securePort: int  #40 (line in Coconut source)
        securePubCert: str  #40 (line in Coconut source)
        securePrivKey: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (secureHost, securePort, securePubCert, securePrivKey,) = _coconut.data_field_getters(4)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    __record_syntax__ = True  #55 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('secureHost', 'securePort', 'securePubCert', 'securePrivKey'))  #55 (line in Coconut source)

class ServerConfig(_coconut.NamedTuple("ServerConfig", [("serverInsecure", 'Maybe[InsecureConfig]'), ("serverSecure", 'Maybe[SecureConfig]')])):  #58 (line in Coconut source)
    """
    data ServerConfig = ServerConfig {
        serverInsecure :: Maybe InsecureConfig,
        serverSecure :: Maybe SecureConfig
    }
    """  #67 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('serverInsecure', 'serverSecure')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        serverInsecure: Maybe[InsecureConfig]  #58 (line in Coconut source)
        serverSecure: Maybe[SecureConfig]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serverInsecure, serverSecure,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls,  #58 (line in Coconut source)
        serverInsecure: Maybe[InsecureConfig]=nothing,  #59 (line in Coconut source)
        serverSecure: Maybe[SecureConfig]=nothing):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (serverInsecure, serverSecure))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #58 (line in Coconut source)
        _field_defaults = {"serverInsecure": __new__.__defaults__[0], "serverSecure": __new__.__defaults__[1]}  #58 (line in Coconut source)
    __record_syntax__ = True  #68 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serverInsecure', 'serverSecure'))  #68 (line in Coconut source)

class RunningServer(_coconut.NamedTuple("RunningServer", [("runningServerInsecure", 'Async[Unit]'), ("runningServerSecure", 'Async[Unit]'), ("runningSocketInsecure", 'TMVar[Socket]'), ("runningSocketSecure", 'TMVar[Socket]')])):  #71 (line in Coconut source)
    """
    data RunningServer
    """  #79 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('runningServerInsecure', 'runningServerSecure', 'runningSocketInsecure', 'runningSocketSecure')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        runningServerInsecure: Async[Unit]  #71 (line in Coconut source)
        runningServerSecure: Async[Unit]  #71 (line in Coconut source)
        runningSocketInsecure: TMVar[Socket]  #71 (line in Coconut source)
        runningSocketSecure: TMVar[Socket]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runningServerInsecure, runningServerSecure, runningSocketInsecure, runningSocketSecure,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runningServerInsecure', 'runningServerSecure', 'runningSocketInsecure', 'runningSocketSecure'))  #71 (line in Coconut source)

class ServerTerminated(Exception):  #82 (line in Coconut source)
    """
    data ServerTerminated = ServerTerminated
    -- an exception: there's no server to ask for its socket
    """  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def runServer(http2: HTTP2Settings, config: ServerConfig, server: Server) -> IO[Unit]:  #89 (line in Coconut source)
    """
    runServer :: HTTP2Settings -> ServerConfig -> Server -> IO ()
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(forkServer)(http2, config, server, waitServer)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runServer)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def runServerWithHandlers(  #96 (line in Coconut source)
    params: ServerParams,  #97 (line in Coconut source)
    config: ServerConfig,  #98 (line in Coconut source)
    handlers: _coconut.typing.Iterable[RpcHandler[T.Any, T.Any]]  #99 (line in Coconut source)
    ) -> IO[Unit]:  #100 (line in Coconut source)
    """
    runServerWithHandlers :: ServerParams -> ServerConfig -> [SomeRpcHandler IO] -> IO ()
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(runServer)(defaultHTTP2Settings, config, mkGrpcServer(params, handlers))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runServerWithHandlers)  #96 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #108 (line in Coconut source)

@do  #107 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
async def _running(  #108 (line in Coconut source)
    http2: HTTP2Settings,  #109 (line in Coconut source)
    config: ServerConfig,  #110 (line in Coconut source)
    server: Server,  #111 (line in Coconut source)
    action: _coconut.typing.Callable[[RunningServer], IO[_coconut_typevar_A_0]]  #112 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #113 (line in Coconut source)
    insecure = await newEmptyTMVarIO  #114 (line in Coconut source)
    secure = await newEmptyTMVarIO  #115 (line in Coconut source)
    return withAsync(  #116 (line in Coconut source)
        _insecurely(http2, config.serverInsecure, insecure, server),  #117 (line in Coconut source)
        lambda first: withAsync(  #118 (line in Coconut source)
            _securely(http2, config.serverSecure, secure, server),  #119 (line in Coconut source)
            lambda second: action(RunningServer(first, second, insecure, secure))))  #120 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def forkServer(  #125 (line in Coconut source)
    http2: HTTP2Settings,  #126 (line in Coconut source)
    config: ServerConfig,  #127 (line in Coconut source)
    server: Server,  #128 (line in Coconut source)
    action: _coconut.typing.Callable[[RunningServer], IO[_coconut_typevar_A_1]]  #129 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #130 (line in Coconut source)
    """
    forkServer :: HTTP2Settings -> ServerConfig -> Server -> (RunningServer -> IO a) -> IO a
    -- the server runs for as long as the action does
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_running)(http2, config, server, action)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkServer)  #125 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _settings(http2: HTTP2Settings) -> _TLS.Settings:  #138 (line in Coconut source)
    return _coconut_tail_call_of(_TLS.defaultSettings._replace)(  #138 (line in Coconut source)
        settingsTimeout=0,  #139 (line in Coconut source)
        settingsConcurrentStreams=http2.http2MaxConcurrentStreams,  #140 (line in Coconut source)
        settingsStreamWindowSize=http2.http2StreamWindowSize,  #141 (line in Coconut source)
        settingsConnectionWindowSize=http2.http2ConnectionWindowSize,  #142 (line in Coconut source)
        settingsPingRateLimit=http2.http2PingRateLimit,  #143 (line in Coconut source)
        settingsEmptyFrameRateLimit=http2.http2EmptyFrameRateLimit,  #144 (line in Coconut source)
        settingsSettingsRateLimit=http2.http2SettingsRateLimit,  #145 (line in Coconut source)
        settingsRstRateLimit=http2.http2RstRateLimit)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #138 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _listening(  #150 (line in Coconut source)
    host: Maybe[HostName],  #151 (line in Coconut source)
    port: int,  #152 (line in Coconut source)
    told: TMVar[Socket],  #153 (line in Coconut source)
    serve: _coconut.typing.Callable[[Socket], IO[Unit]]  #154 (line in Coconut source)
    ) -> IO[Unit]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(resolve(Stream, host, str(port), [AI_PASSIVE(),]).__bind__)(lambda info: bracket(  #156 (line in Coconut source)
        openTCPServerSocket(info),  #157 (line in Coconut source)
        close,  #158 (line in Coconut source)
        lambda sock: atomically(putTMVar(told, sock)).__bind__(lambda _: serve(sock))))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #150 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _insecurely(http2: HTTP2Settings, config: Maybe[InsecureConfig], told: TMVar[Socket], server: Server) -> IO[Unit]:  #163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #163 (line in Coconut source)
            if _coconut.isinstance(config, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(config, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(config)  #163 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #170 (line in Coconut source)
        if _coconut.is_instance(config, _coconut_case_instance_0):  #170 (line in Coconut source)
            return IO.__pure__(())  #170 (line in Coconut source)
        if _coconut.isinstance(config, Just):  #171 (line in Coconut source)
            _coconut_case_config_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(config))[0]  #171 (line in Coconut source)
            return _listening(  #171 (line in Coconut source)
                _coconut_case_config_0.insecureHost,  #172 (line in Coconut source)
                _coconut_case_config_0.insecurePort,  #173 (line in Coconut source)
                told,  #174 (line in Coconut source)
                lambda sock: _TLS.runH2CWithSocket(_settings(http2), sock, server))  #175 (line in Coconut source)


        raise _coconut.NotImplementedError  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('2 http2, config, told, server', {"http2": 'HTTP2Settings', "config": 'Maybe[InsecureConfig]', "told": 'TMVar[Socket]', "server": 'Server', "return": 'IO[Unit]'})  #163 (line in Coconut source)
    def _insecurely(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not _coconut_match_check_0:  #170 (line in Coconut source)
            if _coconut_match_args_len == 4:  #170 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #170 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_0 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #170 (line in Coconut source)
                        _coconut_match_check_0 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #170 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("http2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("told" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("server" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_set_name_http2 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #171 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("told")  #171 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("server")  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #171 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    _coconut_match_set_name_told = _coconut_match_temp_3  #171 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_match_temp_4  #171 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_config = _coconut_match_temp_5[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #171 (line in Coconut source)
                        _coconut_match_check_0 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                http2 = _coconut_match_set_name_http2  #171 (line in Coconut source)
                config = _coconut_match_set_name_config  #171 (line in Coconut source)
                told = _coconut_match_set_name_told  #171 (line in Coconut source)
                server = _coconut_match_set_name_server  #171 (line in Coconut source)

                return _coconut_tail_call_of(_listening)(  #171 (line in Coconut source)
                    config.insecureHost,  #172 (line in Coconut source)
                    config.insecurePort,  #173 (line in Coconut source)
                    told,  #174 (line in Coconut source)
                    lambda sock: _TLS.runH2CWithSocket(_settings(http2), sock, server))  #175 (line in Coconut source)



        if not _coconut_match_check_0:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _insecurely', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #163 (line in Coconut source)




if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def _securely(http2: HTTP2Settings, config: Maybe[SecureConfig], told: TMVar[Socket], server: Server) -> IO[Unit]:  #179 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #179 (line in Coconut source)
            if _coconut.isinstance(config, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(config, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #179 (line in Coconut source)
                pass  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(config)  #179 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(config, _coconut_case_instance_1):  #186 (line in Coconut source)
            return IO.__pure__(())  #186 (line in Coconut source)
        if _coconut.isinstance(config, Just):  #187 (line in Coconut source)
            _coconut_case_config_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(config))[0]  #187 (line in Coconut source)
            return _listening(  #187 (line in Coconut source)
                Just(_coconut_case_config_1.secureHost),  #188 (line in Coconut source)
                _coconut_case_config_1.securePort,  #189 (line in Coconut source)
                told,  #190 (line in Coconut source)
                lambda sock: _TLS.runWithSocket(  #191 (line in Coconut source)
                    _settings(http2),  #192 (line in Coconut source)
                    _TLS.Credentials(_coconut_case_config_1.securePubCert, _coconut_case_config_1.securePrivKey),  #193 (line in Coconut source)
                    sock,  #194 (line in Coconut source)
                    server))  #195 (line in Coconut source)


        raise _coconut.NotImplementedError  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('2 http2, config, told, server', {"http2": 'HTTP2Settings', "config": 'Maybe[SecureConfig]', "told": 'TMVar[Socket]', "server": 'Server', "return": 'IO[Unit]'})  #179 (line in Coconut source)
    def _securely(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if _coconut_match_args_len == 4:  #186 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #186 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #186 (line in Coconut source)
                        _coconut_match_check_1 = None  #186 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("http2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("told" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("server" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_set_name_http2 = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("told")  #187 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("server")  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #187 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    _coconut_match_set_name_told = _coconut_match_temp_9  #187 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_match_temp_10  #187 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_config = _coconut_match_temp_11[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #187 (line in Coconut source)
                        _coconut_match_check_1 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                http2 = _coconut_match_set_name_http2  #187 (line in Coconut source)
                config = _coconut_match_set_name_config  #187 (line in Coconut source)
                told = _coconut_match_set_name_told  #187 (line in Coconut source)
                server = _coconut_match_set_name_server  #187 (line in Coconut source)

                return _coconut_tail_call_of(_listening)(  #187 (line in Coconut source)
                    Just(config.secureHost),  #188 (line in Coconut source)
                    config.securePort,  #189 (line in Coconut source)
                    told,  #190 (line in Coconut source)
                    lambda sock: _TLS.runWithSocket(  #191 (line in Coconut source)
                        _settings(http2),  #192 (line in Coconut source)
                        _TLS.Credentials(config.securePubCert, config.securePrivKey),  #193 (line in Coconut source)
                        sock,  #194 (line in Coconut source)
                        server))  #195 (line in Coconut source)



        if not _coconut_match_check_1:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _securely', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #179 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[BaseException, Unit]')  # type: _coconut.typing.TypeAlias  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[BaseException, Unit]', _coconut.globals())  #200 (line in Coconut source)



@_coconut_tco  #203 (line in Coconut source)
def waitServerSTM(server: RunningServer) -> STM[(_coconut.typing.Tuple[_Result, _Result])]:  #203 (line in Coconut source)
    """
    waitServerSTM :: RunningServer -> STM (Either SomeException (), Either SomeException ())
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(waitCatchSTM(server.runningServerInsecure).__bind__)(lambda insecure: (  #207 (line in Coconut source)
        waitCatchSTM(server.runningServerSecure).__fmap__(lambda secure: (insecure, secure))))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitServerSTM)  #203 (line in Coconut source)


@do  #212 (line in Coconut source)
@_coconut_lazy_annotated  #213 (line in Coconut source)
async def waitServer(server: RunningServer) -> IO[Unit]:  #213 (line in Coconut source)
    """
    waitServer :: RunningServer -> IO ()
    """  #216 (line in Coconut source)
    insecure, secure = await atomically(waitServerSTM(server))  #217 (line in Coconut source)
    return either(  #218 (line in Coconut source)
        throwIO, lambda _: either(throwIO, lambda _: IO.__pure__(()), secure), insecure)  #219 (line in Coconut source)



@_coconut_tco  #223 (line in Coconut source)
def _socket(running: Async[Unit], told: TMVar[Socket]) -> STM[Socket]:  #223 (line in Coconut source)
    return _coconut_tail_call_of((orElse))(  #227 (line in Coconut source)
        waitCatchSTM(running).__bind__(lambda result: throwSTM(  #224 (line in Coconut source)
            result.x if (isinstance)(result, Left) else ServerTerminated())),  #225 (line in Coconut source)
        readTMVar(told))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_socket)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def getInsecureSocket(server: RunningServer) -> STM[Socket]:  #231 (line in Coconut source)
    """
    getInsecureSocket :: RunningServer -> STM Socket
    -- once it's listening
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_socket)(server.runningServerInsecure, server.runningSocketInsecure)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInsecureSocket)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def getSecureSocket(server: RunningServer) -> STM[Socket]:  #239 (line in Coconut source)
    """
    getSecureSocket :: RunningServer -> STM Socket
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_socket)(server.runningServerSecure, server.runningSocketSecure)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSecureSocket)  #239 (line in Coconut source)


def _port(addr: SockAddr) -> int:  #246 (line in Coconut source)
    return T.cast(T.Any, addr)[0]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port)  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def getServerPort(server: RunningServer) -> IO[int]:  #249 (line in Coconut source)
    """
    getServerPort :: RunningServer -> IO PortNumber
    -- of a server with only one of both, or else the insecure one's
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(atomically(  #254 (line in Coconut source)
        (orElse)(  #257 (line in Coconut source)
        (orElse)(  #256 (line in Coconut source)
        readTMVar(server.runningSocketInsecure),  #255 (line in Coconut source)
        readTMVar(server.runningSocketSecure)),  #256 (line in Coconut source)
        _ended(server))  #257 (line in Coconut source)
        ).__bind__(getSocketName).__fmap__)(_port)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getServerPort)  #249 (line in Coconut source)


@do  #261 (line in Coconut source)
@_coconut_lazy_annotated  #262 (line in Coconut source)
async def _ended(server: RunningServer) -> STM[T.Any]:  #262 (line in Coconut source)
    insecure, secure = await waitServerSTM(server)  #263 (line in Coconut source)
    return throwSTM(  #264 (line in Coconut source)
        insecure.x if (isinstance)(insecure, Left)  #265 (line in Coconut source)
        else secure.x if (isinstance)(secure, Left)  #266 (line in Coconut source)
        else ServerTerminated())  #267 (line in Coconut source)



__all__ = [  #271 (line in Coconut source)
    "forkServer",  #272 (line in Coconut source)
    "getInsecureSocket",  #273 (line in Coconut source)
    "getSecureSocket",  #274 (line in Coconut source)
    "getServerPort",  #275 (line in Coconut source)
    "InsecureConfig",  #276 (line in Coconut source)
    "RunningServer",  #277 (line in Coconut source)
    "runServer",  #278 (line in Coconut source)
    "runServerWithHandlers",  #279 (line in Coconut source)
    "SecureConfig",  #280 (line in Coconut source)
    "ServerConfig",  #281 (line in Coconut source)
    "ServerTerminated",  #282 (line in Coconut source)
    "waitServer",  #283 (line in Coconut source)
    "waitServerSTM"]  #284 (line in Coconut source)
