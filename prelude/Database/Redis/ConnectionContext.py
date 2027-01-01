#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4422e5c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Database/Redis/ConnectionContext.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ConnectionContext: connecting to a server, over TCP, TLS, or a
Unix socket.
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



import socket as _socket  #6 (line in Coconut source)
import ssl as _ssl  #7 (line in Coconut source)

from prelude.base.http1 import Connection as ConnectionContext  #9 (line in Coconut source)
from prelude.base.http1 import connect_tcp  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)


class _coconut_union_ConnectAddr(_coconut.union_base):  #13 (line in Coconut source)
    """
    data ConnectAddr = ConnectAddrHostPort HostName PortNumber
                     | ConnectAddrUnixSocket String
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ConnectAddrHostPort], _coconut.typing.Type[ConnectAddrUnixSocket]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConnectAddr]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('ConnectAddrHostPort', 'ConnectAddrUnixSocket')  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ConnectAddr = _coconut.class_named(_coconut_py_str('ConnectAddr'))(_coconut_union_ConnectAddr)  #13 (line in Coconut source)
class ConnectAddrHostPort(_coconut_union_ConnectAddr, _coconut.NamedTuple("ConnectAddrHostPort", [("host", 'str'), ("port", 'int')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('host', 'port')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        host: str  #18 (line in Coconut source)
        port: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #18 (line in Coconut source)
class ConnectAddrUnixSocket(_coconut_union_ConnectAddr, _coconut.NamedTuple("ConnectAddrUnixSocket", [("path", 'str')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('path',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        path: str  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #19 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    ConnectAddr: _coconut.typing.TypeAlias = ConnectAddrHostPort | ConnectAddrUnixSocket  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_ConnectAddr.__union_variants__ = (ConnectAddrHostPort, ConnectAddrUnixSocket)  #13 (line in Coconut source)
    _coconut_union_ConnectAddr.__union__ = _coconut_union_ConnectAddr  #13 (line in Coconut source)
    ConnectAddr = _coconut_union_ConnectAddr  #13 (line in Coconut source)

class ConnectTimeout(Exception):  #22 (line in Coconut source)
    """
    newtype ConnectTimeout = ConnectTimeout ConnectPhase
    -- connecting took longer than connectTimeout
    """  #26 (line in Coconut source)


class ConnectionLostException(Exception):  #29 (line in Coconut source)
    """
    data ConnectionLostException = ConnectionLost
    -- the server closed the connection, or sent something that isn't a reply
    """  #33 (line in Coconut source)


ConnectionLost = ConnectionLostException  #36 (line in Coconut source)


def _connected_unix(path: str, seconds: _coconut.typing.Optional[float]) -> _socket.socket:  #39 (line in Coconut source)
    sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)  #40 (line in Coconut source)
    try:  #41 (line in Coconut source)
        sock.settimeout(seconds)  #42 (line in Coconut source)
        sock.connect(path)  #43 (line in Coconut source)
    except BaseException:  #44 (line in Coconut source)
        sock.close()  #45 (line in Coconut source)
        raise  #46 (line in Coconut source)
    return sock  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected_unix)  #39 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _connected(addr: ConnectAddr, seconds: _coconut.typing.Optional[float]) -> _socket.socket:  #50 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
            if _coconut.isinstance(addr, ConnectAddrHostPort) or _coconut.isinstance(addr, ConnectAddrUnixSocket):  #50 (line in Coconut source)
                pass  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(addr)  #50 (line in Coconut source)
        if _coconut.isinstance(addr, ConnectAddrHostPort):  #52 (line in Coconut source)
            host = addr.host  #52 (line in Coconut source)
            port = addr.port  #52 (line in Coconut source)
            return connect_tcp(host, port, seconds)  #52 (line in Coconut source)
        if _coconut.isinstance(addr, ConnectAddrUnixSocket):  #53 (line in Coconut source)
            path = addr.path  #53 (line in Coconut source)
            return _connected_unix(path, seconds)  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('1 addr, seconds', {"addr": 'ConnectAddr', "seconds": '_coconut.typing.Optional[float]', "return": '_socket.socket'})  #50 (line in Coconut source)
    def _connected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seconds" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seconds")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ConnectAddrHostPort):  #52 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ConnectAddrHostPort and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, ConnectAddrHostPort, 'ConnectAddrHostPort', 2)  #52 (line in Coconut source)
                    _coconut_match_set_name_seconds = _coconut_match_temp_1  #52 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_2[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_2[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                host = _coconut_match_set_name_host  #52 (line in Coconut source)
                port = _coconut_match_set_name_port  #52 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #52 (line in Coconut source)

                return _coconut_tail_call_of(connect_tcp)(host, port, seconds)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seconds" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seconds")  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ConnectAddrUnixSocket):  #53 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ConnectAddrUnixSocket and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, ConnectAddrUnixSocket, 'ConnectAddrUnixSocket', 1)  #53 (line in Coconut source)
                    _coconut_match_set_name_seconds = _coconut_match_temp_4  #53 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                path = _coconut_match_set_name_path  #53 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #53 (line in Coconut source)

                return _coconut_tail_call_of(_connected_unix)(path, seconds)  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _connected', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _secured(addr: ConnectAddr, tls: Maybe[_ssl.SSLContext], sock: _socket.socket) -> _socket.socket:  #56 (line in Coconut source)
        """A socket, with TLS if that's asked for (which a Unix socket doesn't use)."""  #56 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        if _coconut.isinstance(addr, ConnectAddrHostPort) and _coconut.isinstance(tls, Just):  #63 (line in Coconut source)
            host = addr.host  #63 (line in Coconut source)
            context = _coconut.data_fields_tuple(_coconut.fields_of(Just)(tls))[0]  #63 (line in Coconut source)
            return context.wrap_socket(sock, server_hostname=host)  #64 (line in Coconut source)
        return sock  #65 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('2 addr, tls, sock', {"addr": 'ConnectAddr', "tls": 'Maybe[_ssl.SSLContext]', "sock": '_socket.socket', "return": '_socket.socket'})  #56 (line in Coconut source)
    def _secured(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """A socket, with TLS if that's asked for (which a Unix socket doesn't use)."""  #56 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("sock" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #63 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sock")  #63 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, ConnectAddrHostPort)) and (_coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #63 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ConnectAddrHostPort and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ConnectAddrHostPort, 'ConnectAddrHostPort', 2)  #63 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    _coconut_match_set_name_sock = _coconut_match_temp_8  #63 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #63 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_9[0]  #63 (line in Coconut source)
                        _coconut_match_set_name_context = _coconut_match_temp_10[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #63 (line in Coconut source)
                        _coconut_match_check_1 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                host = _coconut_match_set_name_host  #63 (line in Coconut source)
                context = _coconut_match_set_name_context  #63 (line in Coconut source)
                sock = _coconut_match_set_name_sock  #63 (line in Coconut source)

                return _coconut_tail_call_of(context.wrap_socket)(sock, server_hostname=host)  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("sock" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("sock")  #65 (line in Coconut source)
                _coconut_match_set_name_sock = _coconut_match_temp_11  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                sock = _coconut_match_set_name_sock  #65 (line in Coconut source)

                return sock  #65 (line in Coconut source)



        if not _coconut_match_check_1:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _secured', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #56 (line in Coconut source)




def connect(  #68 (line in Coconut source)
    addr: ConnectAddr,  #69 (line in Coconut source)
    timeout: Maybe[int],  #70 (line in Coconut source)
    tls: Maybe[_ssl.SSLContext]  #71 (line in Coconut source)
    ) -> ConnectionContext:  #72 (line in Coconut source)
    """
    connect :: ConnectAddr -> Maybe Int -> Maybe ClientParams -> IO ConnectionContext
    -- within so many microseconds; tls is one of the ssl module's contexts
    """  #76 (line in Coconut source)
    seconds = maybe(None, (_coconut_complex_partial(_coconut.operator.truediv, {1: 1e6}, 2, ())), timeout)  #77 (line in Coconut source)
    try:  #78 (line in Coconut source)
        sock = _connected(addr, seconds)  #79 (line in Coconut source)
    except (TimeoutError, _socket.timeout):  #80 (line in Coconut source)
        raise ConnectTimeout("opening the socket") from None  #81 (line in Coconut source)
    try:  #82 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_KEEPALIVE, 1)  #83 (line in Coconut source)
        return ConnectionContext(_secured(addr, tls, sock))  #84 (line in Coconut source)
    except (TimeoutError, _socket.timeout):  #85 (line in Coconut source)
        sock.close()  #86 (line in Coconut source)
        raise ConnectTimeout("starting TLS") from None  #87 (line in Coconut source)
    except BaseException:  #88 (line in Coconut source)
        sock.close()  #89 (line in Coconut source)
        raise  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #68 (line in Coconut source)


__all__ = [  #93 (line in Coconut source)
    "ConnectionContext", "ConnectAddr", "ConnectAddrHostPort", "ConnectAddrUnixSocket",  #94 (line in Coconut source)
    "ConnectTimeout", "ConnectionLostException", "ConnectionLost", "connect"]  #95 (line in Coconut source)
