#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49e627a4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Client/Connection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Client.Connection (the grapesy package): connections to servers,
which are made again if they're lost, when there's a policy for that.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import ssl as _ssl  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatchSTM  #13 (line in Coconut source)
from prelude.Control.Exception import bracket  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import check  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #27 (line in Coconut source)
from prelude.Network.GRPC.Common.HTTP2Settings import HTTP2Settings  #28 (line in Coconut source)
from prelude.Network.GRPC.Common.HTTP2Settings import defaultHTTP2Settings  #28 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Compression  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Negotation  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import defaultNegotation  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import noCompression  #31 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentType  #34 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentTypeDefault  #34 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ResponseHeaders  #34 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #37 (line in Coconut source)
from prelude.Network.HTTP2.Client import Aux  #38 (line in Coconut source)
from prelude.Network.HTTP2.Client import SendRequest  #38 (line in Coconut source)
import prelude.Network.HTTP2.TLS.Client as _TLS  #39 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import HandshakeFailed  #40 (line in Coconut source)
from prelude.System.Random import randomRIO  #41 (line in Coconut source)


class Address(_coconut.NamedTuple("Address", [("addressHost", 'str'), ("addressPort", 'int'), ("addressAuthority", 'Maybe[str]')])):  #44 (line in Coconut source)
    """
    data Address = Address {
        addressHost :: HostName,
        addressPort :: PortNumber,
        addressAuthority :: Maybe String
            -- who the server is, if not the host (for :authority, and with TLS
            --  also who its certificate has to be for)
    }
    """  #57 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('addressHost', 'addressPort', 'addressAuthority')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        addressHost: str  #44 (line in Coconut source)
        addressPort: int  #44 (line in Coconut source)
        addressAuthority: Maybe[str]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addressHost, addressPort, addressAuthority,) = _coconut.data_field_getters(3)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls,  #44 (line in Coconut source)
        addressHost: str,  #45 (line in Coconut source)
        addressPort: int,  #46 (line in Coconut source)
        addressAuthority: Maybe[str]=nothing):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (addressHost, addressPort, addressAuthority))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #44 (line in Coconut source)
        _field_defaults = {"addressAuthority": __new__.__defaults__[0]}  #44 (line in Coconut source)
    __record_syntax__ = True  #58 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addressHost', 'addressPort', 'addressAuthority'))  #58 (line in Coconut source)

class _coconut_union_ServerValidation(_coconut.union_base):  #61 (line in Coconut source)
    """
    data ServerValidation = ValidateServer CertificateStoreSpec | NoServerValidation
    -- whose certificates are believed: the system's authorities, or those in a file
    """  #65 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ValidateServer], _coconut.typing.Type[NoServerValidation]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ServerValidation]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('ValidateServer', 'NoServerValidation')  #61 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ServerValidation = _coconut.class_named(_coconut_py_str('ServerValidation'))(_coconut_union_ServerValidation)  #61 (line in Coconut source)
class ValidateServer(_coconut_union_ServerValidation, _coconut.NamedTuple("ValidateServer", [("authorities", 'Maybe[str]')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('authorities',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        authorities: Maybe[str]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authorities,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls, authorities: Maybe[str]=nothing):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (authorities,))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #66 (line in Coconut source)
        _field_defaults = {"authorities": __new__.__defaults__[0]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authorities',))  #66 (line in Coconut source)
class NoServerValidation(_coconut_union_ServerValidation, _coconut.collections.namedtuple("NoServerValidation", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)



if TYPE_CHECKING:  #61 (line in Coconut source)
    ServerValidation: _coconut.typing.TypeAlias = ValidateServer | NoServerValidation  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_ServerValidation.__union_variants__ = (ValidateServer, NoServerValidation)  #61 (line in Coconut source)
    _coconut_union_ServerValidation.__union__ = _coconut_union_ServerValidation  #61 (line in Coconut source)
    ServerValidation = _coconut_union_ServerValidation  #61 (line in Coconut source)

class _coconut_union_Server(_coconut.union_base):  #70 (line in Coconut source)
    """
    data Server = ServerInsecure Address | ServerSecure ServerValidation SslKeyLog Address
    -- (Python's ssl module logs keys if the environment says so, by SSLKEYLOGFILE)
    """  #74 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ServerInsecure], _coconut.typing.Type[ServerSecure]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Server]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('ServerInsecure', 'ServerSecure')  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Server = _coconut.class_named(_coconut_py_str('Server'))(_coconut_union_Server)  #70 (line in Coconut source)
class ServerInsecure(_coconut_union_Server, _coconut.NamedTuple("ServerInsecure", [("address", 'Address')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('address',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        address: Address  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address',))  #75 (line in Coconut source)
class ServerSecure(_coconut_union_Server, _coconut.NamedTuple("ServerSecure", [("validation", 'ServerValidation'), ("address", 'Address')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('validation', 'address')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        validation: ServerValidation  #76 (line in Coconut source)
        address: Address  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (validation, address,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('validation', 'address'))  #76 (line in Coconut source)


# When a connection is lost:


if TYPE_CHECKING:  #70 (line in Coconut source)
    Server: _coconut.typing.TypeAlias = ServerInsecure | ServerSecure  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_Server.__union_variants__ = (ServerInsecure, ServerSecure)  #70 (line in Coconut source)
    _coconut_union_Server.__union__ = _coconut_union_Server  #70 (line in Coconut source)
    Server = _coconut_union_Server  #70 (line in Coconut source)

class _coconut_union_ReconnectTo(_coconut.union_base):  #82 (line in Coconut source)
    """
    data ReconnectTo = ReconnectToPrevious | ReconnectToOriginal | ReconnectToNew Server
    """  #85 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReconnectToPrevious], _coconut.typing.Type[ReconnectToOriginal], _coconut.typing.Type[ReconnectToNew]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReconnectTo]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('ReconnectToPrevious', 'ReconnectToOriginal', 'ReconnectToNew')  #82 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ReconnectTo = _coconut.class_named(_coconut_py_str('ReconnectTo'))(_coconut_union_ReconnectTo)  #82 (line in Coconut source)
class ReconnectToPrevious(_coconut_union_ReconnectTo, _coconut.collections.namedtuple("ReconnectToPrevious", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class ReconnectToOriginal(_coconut_union_ReconnectTo, _coconut.collections.namedtuple("ReconnectToOriginal", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class ReconnectToNew(_coconut_union_ReconnectTo, _coconut.NamedTuple("ReconnectToNew", [("server", 'Server')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('server',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        server: Server  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (server,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('server',))  #88 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    ReconnectTo: _coconut.typing.TypeAlias = ReconnectToPrevious | ReconnectToOriginal | ReconnectToNew  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_ReconnectTo.__union_variants__ = (ReconnectToPrevious, ReconnectToOriginal, ReconnectToNew)  #82 (line in Coconut source)
    _coconut_union_ReconnectTo.__union__ = _coconut_union_ReconnectTo  #82 (line in Coconut source)
    ReconnectTo = _coconut_union_ReconnectTo  #82 (line in Coconut source)

class ReconnectPolicy(_coconut.NamedTuple("ReconnectPolicy", [("runReconnectPolicy", 'IO[AnyReconnectDecision]')])):  #91 (line in Coconut source)
    """
    newtype ReconnectPolicy = ReconnectPolicy {runReconnectPolicy :: IO ReconnectDecision}
    -- which can take its time
    """  #95 (line in Coconut source)


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('runReconnectPolicy',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        runReconnectPolicy: IO[AnyReconnectDecision]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runReconnectPolicy,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runReconnectPolicy',))  #91 (line in Coconut source)

class Reconnect(_coconut.NamedTuple("Reconnect", [("reconnectTo", 'ReconnectTo'), ("nextPolicy", 'ReconnectPolicy'), ("onReconnect", 'Maybe[IO[Unit]]')])):  #98 (line in Coconut source)
    """
    data Reconnect = Reconnect {
        reconnectTo :: ReconnectTo,
        nextPolicy :: ReconnectPolicy,
            -- if that fails too (once it's connected, connReconnectPolicy
            --  counts again)
        onReconnect :: Maybe (IO ())
    }
    """  #111 (line in Coconut source)


    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('reconnectTo', 'nextPolicy', 'onReconnect')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        reconnectTo: ReconnectTo  #98 (line in Coconut source)
        nextPolicy: ReconnectPolicy  #98 (line in Coconut source)
        onReconnect: Maybe[IO[Unit]]  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reconnectTo, nextPolicy, onReconnect,) = _coconut.data_field_getters(3)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    def __new__(cls,  #98 (line in Coconut source)
        reconnectTo: ReconnectTo,  #99 (line in Coconut source)
        nextPolicy: ReconnectPolicy,  #100 (line in Coconut source)
        onReconnect: Maybe[IO[Unit]]=nothing):  #101 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (reconnectTo, nextPolicy, onReconnect))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #98 (line in Coconut source)
        _field_defaults = {"onReconnect": __new__.__defaults__[0]}  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reconnectTo', 'nextPolicy', 'onReconnect'))  #98 (line in Coconut source)

class _coconut_union_AnyReconnectDecision(_coconut.union_base):  #114 (line in Coconut source)
    """
    data ReconnectDecision = DontReconnect | DoReconnect Reconnect
    """  #117 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DontReconnect], _coconut.typing.Type[DoReconnect]], ...]]'  #114 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyReconnectDecision]]'  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        _coconut_union_variants = ('DontReconnect', 'DoReconnect')  #114 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyReconnectDecision = _coconut.class_named(_coconut_py_str('AnyReconnectDecision'))(_coconut_union_AnyReconnectDecision)  #114 (line in Coconut source)
class DontReconnect(_coconut_union_AnyReconnectDecision, _coconut.collections.namedtuple("DontReconnect", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

class DoReconnect(_coconut_union_AnyReconnectDecision, _coconut.NamedTuple("DoReconnect", [("reconnect", 'Reconnect')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('reconnect',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        reconnect: Reconnect  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reconnect,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reconnect',))  #119 (line in Coconut source)


#: dontReconnect :: ReconnectPolicy
if TYPE_CHECKING:  #114 (line in Coconut source)
    AnyReconnectDecision: _coconut.typing.TypeAlias = DontReconnect | DoReconnect  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    _coconut_union_AnyReconnectDecision.__union_variants__ = (DontReconnect, DoReconnect)  #114 (line in Coconut source)
    _coconut_union_AnyReconnectDecision.__union__ = _coconut_union_AnyReconnectDecision  #114 (line in Coconut source)
    AnyReconnectDecision = _coconut_union_AnyReconnectDecision  #114 (line in Coconut source)

dontReconnect: ReconnectPolicy = ReconnectPolicy(IO.__pure__(DontReconnect()))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


def exponentialBackoff(  #126 (line in Coconut source)
    waitFor: _coconut.typing.Callable[[int], IO[T.Any]],  #127 (line in Coconut source)
    factor: float,  #128 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[float, float]),  #129 (line in Coconut source)
    attempts: int  #130 (line in Coconut source)
    ) -> ReconnectPolicy:  #131 (line in Coconut source)
    """
    exponentialBackoff :: (Int -> IO ()) -> Double -> (Double, Double) -> Word -> ReconnectPolicy
    -- waits a time between the bounds, in seconds, which are multiplied after
    --  each attempt (threadDelay is what usually waits, in microseconds)
    """  #136 (line in Coconut source)
    return dontReconnect if attempts <= 0 else ReconnectPolicy(  #137 (line in Coconut source)
        randomRIO((float(bounds[0]), float(bounds[1])))  #138 (line in Coconut source)
        .__bind__(lambda delay: waitFor(round(delay * 1000000)))  #139 (line in Coconut source)
        .__fmap__(lambda _: DoReconnect(Reconnect(ReconnectToOriginal(), exponentialBackoff(  #140 (line in Coconut source)
            waitFor,  #141 (line in Coconut source)
            factor,  #142 (line in Coconut source)
            (bounds[0] * factor, bounds[1] * factor),  #143 (line in Coconut source)
            attempts - 1)))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBackoff)  #126 (line in Coconut source)


class ConnParams(_coconut.NamedTuple("ConnParams", [("connCompression", 'Negotation'), ("connInitCompression", 'Maybe[Compression]'), ("connDefaultTimeout", 'Maybe[Timeout]'), ("connReconnectPolicy", 'ReconnectPolicy'), ("connOnConnection", 'IO[T.Any]'), ("connContentType", 'Maybe[ContentType]'), ("connVerifyHeaders", 'bool'), ("connHTTP2Settings", 'HTTP2Settings'), ("connKeepAlive", 'int')])):  #149 (line in Coconut source)
    """
    data ConnParams = ConnParams {
        connCompression :: Negotation,
        connInitCompression :: Maybe Compression,
            -- of inputs, until the server has said what it can read (without
            --  one, they aren't compressed before that)
        connDefaultTimeout :: Maybe Timeout,
        connReconnectPolicy :: ReconnectPolicy,
        connOnConnection :: IO (),          -- done each time it's connected
        connContentType :: Maybe ContentType,
        connVerifyHeaders :: Bool,
            -- whether a response's head has to be right in every way
        connHTTP2Settings :: HTTP2Settings,
        connKeepAlive :: Int
            -- how many seconds a server may be silent during a call, or 0 for
            --  any time; after half of that, it's asked whether it's there
    }
    """  #177 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('connCompression', 'connInitCompression', 'connDefaultTimeout', 'connReconnectPolicy', 'connOnConnection', 'connContentType', 'connVerifyHeaders', 'connHTTP2Settings', 'connKeepAlive')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        connCompression: Negotation  #149 (line in Coconut source)
        connInitCompression: Maybe[Compression]  #149 (line in Coconut source)
        connDefaultTimeout: Maybe[Timeout]  #149 (line in Coconut source)
        connReconnectPolicy: ReconnectPolicy  #149 (line in Coconut source)
        connOnConnection: IO[T.Any]  #149 (line in Coconut source)
        connContentType: Maybe[ContentType]  #149 (line in Coconut source)
        connVerifyHeaders: bool  #149 (line in Coconut source)
        connHTTP2Settings: HTTP2Settings  #149 (line in Coconut source)
        connKeepAlive: int  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connCompression, connInitCompression, connDefaultTimeout, connReconnectPolicy, connOnConnection, connContentType, connVerifyHeaders, connHTTP2Settings, connKeepAlive,) = _coconut.data_field_getters(9)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    def __new__(cls,  #149 (line in Coconut source)
        connCompression: Negotation=defaultNegotation,  #150 (line in Coconut source)
        connInitCompression: Maybe[Compression]=nothing,  #151 (line in Coconut source)
        connDefaultTimeout: Maybe[Timeout]=nothing,  #152 (line in Coconut source)
        connReconnectPolicy: ReconnectPolicy=dontReconnect,  #153 (line in Coconut source)
        connOnConnection: IO[T.Any]=IO.__pure__(()),  #154 (line in Coconut source)
        connContentType: Maybe[ContentType]=Just(ContentTypeDefault()),  #155 (line in Coconut source)
        connVerifyHeaders: bool=False,  #156 (line in Coconut source)
        connHTTP2Settings: HTTP2Settings=defaultHTTP2Settings,  #157 (line in Coconut source)
        connKeepAlive: int=0):  #158 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connCompression, connInitCompression, connDefaultTimeout, connReconnectPolicy, connOnConnection, connContentType, connVerifyHeaders, connHTTP2Settings, connKeepAlive))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #149 (line in Coconut source)
        _field_defaults = {"connCompression": __new__.__defaults__[0], "connInitCompression": __new__.__defaults__[1], "connDefaultTimeout": __new__.__defaults__[2], "connReconnectPolicy": __new__.__defaults__[3], "connOnConnection": __new__.__defaults__[4], "connContentType": __new__.__defaults__[5], "connVerifyHeaders": __new__.__defaults__[6], "connHTTP2Settings": __new__.__defaults__[7], "connKeepAlive": __new__.__defaults__[8]}  #149 (line in Coconut source)
    __record_syntax__ = True  #178 (line in Coconut source)


    #: defaultConnParams :: ConnParams
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connCompression', 'connInitCompression', 'connDefaultTimeout', 'connReconnectPolicy', 'connOnConnection', 'connContentType', 'connVerifyHeaders', 'connHTTP2Settings', 'connKeepAlive'))  #178 (line in Coconut source)

defaultConnParams: ConnParams = ConnParams()  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


# Connections:


class ConnectionOutOfScope(Exception):  #188 (line in Coconut source)
    """
    data ConnectionOutOfScope = ConnectionOutOfScope
    -- an exception: a call on a connection that has been closed
    """  #192 (line in Coconut source)


class _coconut_union__State(_coconut.union_base):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NotReady], _coconut.typing.Type[_Ready], _coconut.typing.Type[_Abandoned]], ...]]'  #195 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__State]]'  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        _coconut_union_variants = ('_NotReady', '_Ready', '_Abandoned')  #195 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__State = _coconut.class_named(_coconut_py_str('_State'))(_coconut_union__State)  #195 (line in Coconut source)
class _NotReady(_coconut_union__State, _coconut.collections.namedtuple("_NotReady", ()), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)

class _Ready(_coconut_union__State, _coconut.NamedTuple("_Ready", [("send", 'SendRequest')]), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('send',)  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        send: SendRequest  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (send,) = _coconut.data_field_getters(1)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('send',))  #197 (line in Coconut source)
class _Abandoned(_coconut_union__State, _coconut.NamedTuple("_Abandoned", [("why", 'BaseException')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('why',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        why: BaseException  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (why,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('why',))  #198 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    _State: _coconut.typing.TypeAlias = _NotReady | _Ready | _Abandoned  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    _coconut_union__State.__union_variants__ = (_NotReady, _Ready, _Abandoned)  #195 (line in Coconut source)
    _coconut_union__State.__union__ = _coconut_union__State  #195 (line in Coconut source)
    _State = _coconut_union__State  #195 (line in Coconut source)

# (how to compress what's sent, once that's known)
class Connection(_coconut.NamedTuple("Connection", [("connParams", 'ConnParams'), ("outbound", 'TVar[Maybe[Compression]]'), ("state", 'TVar[_State]'), ("isClosed", 'TVar[bool]')])):  #201 (line in Coconut source)
    """
    data Connection
    """  #210 (line in Coconut source)


    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('connParams', 'outbound', 'state', 'isClosed')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        connParams: ConnParams  #201 (line in Coconut source)
        outbound: TVar[Maybe[Compression]]  #201 (line in Coconut source)
        state: TVar[_State]  #201 (line in Coconut source)
        isClosed: TVar[bool]  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connParams, outbound, state, isClosed,) = _coconut.data_field_getters(4)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connParams', 'outbound', 'state', 'isClosed'))  #201 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def withConnection(  #213 (line in Coconut source)
    params: ConnParams,  #214 (line in Coconut source)
    server: Server,  #215 (line in Coconut source)
    action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]  #216 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #217 (line in Coconut source)
    """
    withConnection :: ConnParams -> Server -> (Connection -> IO a) -> IO a
    -- doesn't wait until it's connected: the first call does
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openConnection(params, server), closeConnection, action)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnection)  #213 (line in Coconut source)


_NOT_READY: _State = _NotReady()  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)


@do  #228 (line in Coconut source)
@_coconut_lazy_annotated  #229 (line in Coconut source)
async def openConnection(params: ConnParams, server: Server) -> IO[Connection]:  #229 (line in Coconut source)
    """
    openConnection :: ConnParams -> Server -> IO Connection
    """  #232 (line in Coconut source)
    outbound = await newTVarIO(params.connInitCompression)  #233 (line in Coconut source)
    state = await newTVarIO(_NOT_READY)  #234 (line in Coconut source)
    isClosed = await newTVarIO(False)  #235 (line in Coconut source)
    conn = Connection(params, outbound, state, isClosed)  #236 (line in Coconut source)
    await forkIO(_stay_connected(  #237 (line in Coconut source)
        conn, server, server, params.connOnConnection, params.connReconnectPolicy))  #238 (line in Coconut source)
    return IO.__pure__(conn)  #240 (line in Coconut source)



@_coconut_tco  #243 (line in Coconut source)
def closeConnection(conn: Connection) -> IO[Unit]:  #243 (line in Coconut source)
    """
    closeConnection :: Connection -> IO ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #247 (line in Coconut source)
        writeTVar(conn.isClosed, True)  #248 (line in Coconut source)
        .__bind__(lambda _: writeTVar(conn.state, _Abandoned(ConnectionOutOfScope()))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeConnection)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _until_closed(conn: Connection) -> STM[T.Any]:  #253 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(conn.isClosed).__bind__)(  #253 (line in Coconut source)
        check)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_closed)  #253 (line in Coconut source)


@do  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
async def _until_lost(conn: Connection, send: SendRequest) -> STM[T.Any]:  #259 (line in Coconut source)
    """Until a call has found out that there's nobody there any more."""  #260 (line in Coconut source)
    state = await readTVar(conn.state)  #261 (line in Coconut source)
    return check(not ((_coconut.isinstance)(state, _Ready) and state.send is send))  #262 (line in Coconut source)



@do  #265 (line in Coconut source)
@_coconut_lazy_annotated  #266 (line in Coconut source)
async def _set_unless_closed(conn: Connection, state: _State) -> STM[T.Any]:  #266 (line in Coconut source)
    return (  #267 (line in Coconut source)
        STM.__pure__(())  #268 (line in Coconut source)
        if await readTVar(conn.isClosed)  #269 (line in Coconut source)
        else writeTVar(conn.state, state))  #270 (line in Coconut source)



@do  #274 (line in Coconut source)
@_coconut_lazy_annotated  #275 (line in Coconut source)
async def _stay_connected(  #275 (line in Coconut source)
    conn: Connection,  #276 (line in Coconut source)
    original: Server,  #277 (line in Coconut source)
    server: Server,  #278 (line in Coconut source)
    onConnection: IO[T.Any],  #279 (line in Coconut source)
    policy: ReconnectPolicy  #280 (line in Coconut source)
    ) -> IO[T.Any]:  #281 (line in Coconut source)
    wasReady = await newTVarIO(False)  #282 (line in Coconut source)
    isGoing = await newTVarIO(False)  #283 (line in Coconut source)

    @do  #285 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SendRequest": lambda: not TYPE_CHECKING and SendRequest, "Aux": lambda: not TYPE_CHECKING and Aux, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #286 (line in Coconut source)
    async def connected(send: SendRequest, aux: Aux) -> IO[T.Any]:  #286 (line in Coconut source)
        await atomically(writeTVar(wasReady, True))  #287 (line in Coconut source)
        await atomically(_set_unless_closed(conn, _Ready(send)))  #288 (line in Coconut source)
        await onConnection  #289 (line in Coconut source)
        # (calls that the server takes longer for don't keep others waiting for
        #  a new connection)
        await atomically(  #292 (line in Coconut source)
            (orElse)(  #295 (line in Coconut source)
            (orElse)(  #294 (line in Coconut source)
            _until_closed(conn),  #293 (line in Coconut source)
            aux.auxGoingAway),  #294 (line in Coconut source)
            _until_lost(conn, send)))  #295 (line in Coconut source)
        await atomically(noteDisconnected(conn, send))  #297 (line in Coconut source)
        await atomically(writeTVar(isGoing, True))  #298 (line in Coconut source)
        return atomically((orElse)(_until_closed(conn), aux.auxIsDrained))  #299 (line in Coconut source)


    connection = await async_(_connect(conn, server, connected))  #301 (line in Coconut source)
    ended = await atomically(  #302 (line in Coconut source)
        (orElse)(  #304 (line in Coconut source)
        waitCatchSTM(connection),  #303 (line in Coconut source)
        readTVar(isGoing).__bind__(check).__fmap__(Right)))  #304 (line in Coconut source)
    if await readTVarIO(conn.isClosed):  #306 (line in Coconut source)
        return IO.__pure__(())  #307 (line in Coconut source)
    await atomically(_set_unless_closed(conn, _NotReady()))  #308 (line in Coconut source)
    current = (  #309 (line in Coconut source)
        conn.connParams.connReconnectPolicy if await readTVarIO(wasReady) else policy)  #310 (line in Coconut source)
    # (who the server is won't change by trying again)
    isFatal = (isinstance)(ended, Left) and (isinstance)(ended.x, (  #313 (line in Coconut source)
        _ssl.SSLError, HandshakeFailed))  #314 (line in Coconut source)
    decided = await try_(  #316 (line in Coconut source)
        IO.__pure__(DontReconnect()) if isFatal else current.runReconnectPolicy)  #317 (line in Coconut source)
    _coconut_case_match_to_0 = decided  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #320 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #320 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #320 (line in Coconut source)
            _coconut_match_set_name_to = _coconut.unmatched  #320 (line in Coconut source)
            _coconut_match_set_name_nextPolicy = _coconut.unmatched  #320 (line in Coconut source)
            _coconut_match_set_name_onReconnect = _coconut.unmatched  #320 (line in Coconut source)
            to = _coconut.unmatched  #320 (line in Coconut source)
            nextPolicy = _coconut.unmatched  #320 (line in Coconut source)
            onReconnect = _coconut.unmatched  #320 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #320 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #320 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, DoReconnect):  #320 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is DoReconnect and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, DoReconnect, 'DoReconnect', 1)  #320 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #320 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #320 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Reconnect):  #320 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Reconnect and _coconut.len(_coconut_match_temp_3) == 3 else _coconut_match_data_fields(_coconut_match_temp_3, Reconnect, 'Reconnect', 3)  #320 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #320 (line in Coconut source)
                                _coconut_match_set_name_to = _coconut_match_temp_4[0]  #320 (line in Coconut source)
                                _coconut_match_set_name_nextPolicy = _coconut_match_temp_4[1]  #320 (line in Coconut source)
                                _coconut_match_set_name_onReconnect = _coconut_match_temp_4[2]  #320 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #320 (line in Coconut source)
        if _coconut_case_match_check_0:  #320 (line in Coconut source)
            to = _coconut_match_set_name_to  #320 (line in Coconut source)
            nextPolicy = _coconut_match_set_name_nextPolicy  #320 (line in Coconut source)
            onReconnect = _coconut_match_set_name_onReconnect  #320 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #320 (line in Coconut source)
        return _stay_connected(  #321 (line in Coconut source)
            conn,  #322 (line in Coconut source)
            original,  #323 (line in Coconut source)
            _target(to, original, server),  #324 (line in Coconut source)
            fromMaybe(conn.connParams.connOnConnection, onReconnect),  #325 (line in Coconut source)
            nextPolicy)  #326 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # (something's wrong with the policy)  #328 (line in Coconut source)
        if TYPE_CHECKING:  # (something's wrong with the policy)  #328 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # (something's wrong with the policy)  #328 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  # (something's wrong with the policy)  #328 (line in Coconut source)
            err = _coconut.unmatched  # (something's wrong with the policy)  #328 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  # (something's wrong with the policy)  #328 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  # (something's wrong with the policy)  #328 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  # (something's wrong with the policy)  #328 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_5[0]  # (something's wrong with the policy)  #328 (line in Coconut source)
                _coconut_case_match_check_0 = True  # (something's wrong with the policy)  #328 (line in Coconut source)
        if _coconut_case_match_check_0:  # (something's wrong with the policy)  #328 (line in Coconut source)
            err = _coconut_match_set_name_err  # (something's wrong with the policy)  #328 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # (something's wrong with the policy)  #328 (line in Coconut source)
            return atomically(_set_unless_closed(conn, _Abandoned(err)))  #329 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #330 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #330 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #330 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #330 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #330 (line in Coconut source)
            return atomically(_set_unless_closed(conn, _Abandoned(  #331 (line in Coconut source)
                either(ident, lambda _: ConnectionOutOfScope(), ended))))  #332 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #319 (line in Coconut source)
                _coconut.match_already_handled()  #319 (line in Coconut source)
            else:  #319 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #319 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #319 (line in Coconut source)
            assert not _coconut.isinstance(decided, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #319 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    def _target(to: ReconnectTo, original: Server, previous: Server) -> Server:  #336 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #336 (line in Coconut source)
            if _coconut.isinstance(to, ReconnectToPrevious) or _coconut.isinstance(to, ReconnectToOriginal) or _coconut.isinstance(to, ReconnectToNew):  #336 (line in Coconut source)
                pass  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(to)  #336 (line in Coconut source)
        if _coconut.isinstance(to, ReconnectToPrevious):  #338 (line in Coconut source)
            return previous  #338 (line in Coconut source)
        if _coconut.isinstance(to, ReconnectToOriginal):  #339 (line in Coconut source)
            return original  #339 (line in Coconut source)
        if _coconut.isinstance(to, ReconnectToNew):  #340 (line in Coconut source)
            server = to.server  #340 (line in Coconut source)
            return server  #340 (line in Coconut source)


        raise _coconut.NotImplementedError  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    @_coconut_match_params('1 to, original, previous', {"to": 'ReconnectTo', "original": 'Server', "previous": 'Server', "return": 'Server'})  #336 (line in Coconut source)
    def _target(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
        if not _coconut_match_check_0:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("previous" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("previous")  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ReconnectToPrevious):  #338 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is ReconnectToPrevious and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, ReconnectToPrevious, 'ReconnectToPrevious', 0)  #338 (line in Coconut source)
                    _coconut_match_set_name_previous = _coconut_match_temp_8  #338 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_0 = True  #338 (line in Coconut source)
            if _coconut_match_check_0:  #338 (line in Coconut source)
                previous = _coconut_match_set_name_previous  #338 (line in Coconut source)

                return previous  #338 (line in Coconut source)

        if not _coconut_match_check_0:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("original" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_set_name_original = _coconut_match_args[1]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ReconnectToOriginal):  #339 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ReconnectToOriginal and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, ReconnectToOriginal, 'ReconnectToOriginal', 0)  #339 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_0 = True  #339 (line in Coconut source)
            if _coconut_match_check_0:  #339 (line in Coconut source)
                original = _coconut_match_set_name_original  #339 (line in Coconut source)

                return original  #339 (line in Coconut source)

        if not _coconut_match_check_0:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 3:  #340 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ReconnectToNew):  #340 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ReconnectToNew and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ReconnectToNew, 'ReconnectToNew', 1)  #340 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_server = _coconut_match_temp_13[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_0 = True  #340 (line in Coconut source)
            if _coconut_match_check_0:  #340 (line in Coconut source)
                server = _coconut_match_set_name_server  #340 (line in Coconut source)

                return server  #340 (line in Coconut source)



        if _coconut_match_check_0 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _target', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




@_coconut_tco  #343 (line in Coconut source)
def _authority(address: Address) -> str:  #343 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(  #343 (line in Coconut source)
        f"[{address.addressHost}]:{address.addressPort}"  #344 (line in Coconut source)
        if ":" in address.addressHost  #345 (line in Coconut source)
        else f"{address.addressHost}:{address.addressPort}",  #346 (line in Coconut source)
        address.addressAuthority)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_authority)  #343 (line in Coconut source)


if TYPE_CHECKING:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def _connect(conn: Connection, server: Server, client: T.Any) -> IO[T.Any]:  #351 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #351 (line in Coconut source)
            if _coconut.isinstance(server, ServerInsecure) or _coconut.isinstance(server, ServerSecure):  #351 (line in Coconut source)
                pass  #351 (line in Coconut source)
            else:  #351 (line in Coconut source)
                _coconut.match_must_be_total(server)  #351 (line in Coconut source)
        if _coconut.isinstance(server, ServerInsecure):  #353 (line in Coconut source)
            _coconut_case_address_0 = server.address  #353 (line in Coconut source)
            _coconut_case_settings_0 = _settings(conn.connParams)  #354 (line in Coconut source)
            return _TLS.runH2CWithConfig(  #355 (line in Coconut source)
                _TLS.defaultClientConfig(_coconut_case_settings_0, _authority(_coconut_case_address_0)),  #356 (line in Coconut source)
                _coconut_case_settings_0, _coconut_case_address_0.addressHost,  #358 (line in Coconut source)
                _coconut_case_address_0.addressPort,  #359 (line in Coconut source)
                client)  #360 (line in Coconut source)
        if _coconut.isinstance(server, ServerSecure):  #362 (line in Coconut source)
            validation = server.validation  #362 (line in Coconut source)
            _coconut_case_address_1 = server.address  #362 (line in Coconut source)
            _coconut_case_settings_1 = _validating(_settings(conn.connParams), validation)  #363 (line in Coconut source)
            return _TLS.runWithConfig(  #364 (line in Coconut source)
                _TLS.defaultClientConfig(_coconut_case_settings_1, _authority(_coconut_case_address_1)),  #365 (line in Coconut source)
                _coconut_case_settings_1, _coconut_case_address_1.addressHost,  #367 (line in Coconut source)
                _coconut_case_address_1.addressPort,  #368 (line in Coconut source)
                client)  #369 (line in Coconut source)


        raise _coconut.NotImplementedError  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    @_coconut_match_params('2 conn, server, client', {"conn": 'Connection', "server": 'Server', "client": 'T.Any', "return": 'IO[T.Any]'})  #351 (line in Coconut source)
    def _connect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #351 (line in Coconut source)
        if not _coconut_match_check_1:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #353 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("conn" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("client" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #353 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #353 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("client")  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ServerInsecure):  #353 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ServerInsecure and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, ServerInsecure, 'ServerInsecure', 1)  #353 (line in Coconut source)
                    _coconut_match_set_name_client = _coconut_match_temp_15  #353 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #353 (line in Coconut source)
                        _coconut_match_set_name_address = _coconut_match_temp_16[0]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_1 = True  #353 (line in Coconut source)
            if _coconut_match_check_1:  #353 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #353 (line in Coconut source)
                address = _coconut_match_set_name_address  #353 (line in Coconut source)
                client = _coconut_match_set_name_client  #353 (line in Coconut source)

                settings = _settings(conn.connParams)  #354 (line in Coconut source)
                return _coconut_tail_call_of(_TLS.runH2CWithConfig)(  #355 (line in Coconut source)
                    _TLS.defaultClientConfig(settings, _authority(address)),  #356 (line in Coconut source)
                    settings,  #357 (line in Coconut source)
                    address.addressHost,  #358 (line in Coconut source)
                    address.addressPort,  #359 (line in Coconut source)
                    client)  #360 (line in Coconut source)

        if not _coconut_match_check_1:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("conn" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("client" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #362 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("client")  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ServerSecure):  #362 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is ServerSecure and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, ServerSecure, 'ServerSecure', 2)  #362 (line in Coconut source)
                    _coconut_match_set_name_client = _coconut_match_temp_18  #362 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_validation = _coconut_match_temp_19[0]  #362 (line in Coconut source)
                        _coconut_match_set_name_address = _coconut_match_temp_19[1]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #362 (line in Coconut source)
                validation = _coconut_match_set_name_validation  #362 (line in Coconut source)
                address = _coconut_match_set_name_address  #362 (line in Coconut source)
                client = _coconut_match_set_name_client  #362 (line in Coconut source)

                settings = _validating(_settings(conn.connParams), validation)  #363 (line in Coconut source)
                return _coconut_tail_call_of(_TLS.runWithConfig)(  #364 (line in Coconut source)
                    _TLS.defaultClientConfig(settings, _authority(address)),  #365 (line in Coconut source)
                    settings,  #366 (line in Coconut source)
                    address.addressHost,  #367 (line in Coconut source)
                    address.addressPort,  #368 (line in Coconut source)
                    client)  #369 (line in Coconut source)



        if _coconut_match_check_1 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _connect', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




@_coconut_tco  #373 (line in Coconut source)
def _settings(params: ConnParams) -> _TLS.Settings:  #373 (line in Coconut source)
    _coconut_where_http2_0 = params.connHTTP2Settings  #383 (line in Coconut source)


    return _coconut_tail_call_of(_TLS.defaultSettings._replace)(  #373 (line in Coconut source)
        settingsConcurrentStreams=_coconut_where_http2_0.http2MaxConcurrentStreams,  #374 (line in Coconut source)
        settingsStreamWindowSize=_coconut_where_http2_0.http2StreamWindowSize,  #375 (line in Coconut source)
        settingsConnectionWindowSize=_coconut_where_http2_0.http2ConnectionWindowSize,  #376 (line in Coconut source)
        settingsPingRateLimit=_coconut_where_http2_0.http2PingRateLimit,  #377 (line in Coconut source)
        settingsEmptyFrameRateLimit=_coconut_where_http2_0.http2EmptyFrameRateLimit,  #378 (line in Coconut source)
        settingsSettingsRateLimit=_coconut_where_http2_0.http2SettingsRateLimit,  #379 (line in Coconut source)
        settingsRstRateLimit=_coconut_where_http2_0.http2RstRateLimit,  #380 (line in Coconut source)
        settingsTimeout=params.connKeepAlive)  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #373 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _validating(settings: _TLS.Settings, validation: ServerValidation) -> _TLS.Settings:  #386 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #386 (line in Coconut source)
            if _coconut.isinstance(validation, NoServerValidation) or _coconut.isinstance(validation, ValidateServer):  #386 (line in Coconut source)
                pass  #386 (line in Coconut source)
            else:  #386 (line in Coconut source)
                _coconut.match_must_be_total(validation)  #386 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        if _coconut.isinstance(validation, NoServerValidation):  #388 (line in Coconut source)
            return settings._replace(settingsValidateCert=False)  #388 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #389 (line in Coconut source)
        if _coconut.isinstance(validation, ValidateServer) and _coconut.is_instance(validation.authorities, _coconut_case_instance_0) and _coconut.bool():  #389 (line in Coconut source)
            return settings  #389 (line in Coconut source)
        if _coconut.isinstance(validation, ValidateServer):  #390 (line in Coconut source)
            authorities = _coconut_sentinel  #390 (line in Coconut source)
            return settings._replace(  #390 (line in Coconut source)
                settingsTLSContext=lambda: _ssl.create_default_context(  #391 (line in Coconut source)
                    cafile=fromMaybe("", authorities)))  #392 (line in Coconut source)


        # For calls:


        raise _coconut.NotImplementedError  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('2 settings, validation', {"settings": '_TLS.Settings', "validation": 'ServerValidation', "return": '_TLS.Settings'})  #386 (line in Coconut source)
    def _validating(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        if not _coconut_match_check_2:  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("settings" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, NoServerValidation):  #388 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is NoServerValidation and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, NoServerValidation, 'NoServerValidation', 0)  #388 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_2 = True  #388 (line in Coconut source)
            if _coconut_match_check_2:  #388 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #388 (line in Coconut source)

                return _coconut_tail_call_of(settings._replace)(settingsValidateCert=False)  #388 (line in Coconut source)

        if not _coconut_match_check_2:  #389 (line in Coconut source)
            if not TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], ValidateServer)) if _coconut_match_args_len == 2 else False  #389 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #389 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("settings" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #389 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #389 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, ValidateServer)):  #389 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ValidateServer and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ValidateServer, 'ValidateServer', 1)  #389 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #389 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #389 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #389 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #389 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                                        _coconut_match_check_2 = True  #389 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #389 (line in Coconut source)
                                    _coconut_match_check_2 = None  #389 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_24, Nothing, 'Nothing', 0, ())  #389 (line in Coconut source)
                if _coconut_match_check_2:  #389 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #389 (line in Coconut source)

                    return settings  #389 (line in Coconut source)

        if not _coconut_match_check_2:  #390 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #390 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("settings" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_args[0]  #390 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #390 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, ValidateServer)):  #390 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ValidateServer and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ValidateServer, 'ValidateServer', 1)  #390 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #390 (line in Coconut source)
                            _coconut_match_set_name_authorities = _coconut_match_temp_27[0]  #390 (line in Coconut source)
                            if not _coconut_match_kwargs:  #390 (line in Coconut source)
                                _coconut_match_check_2 = True  #390 (line in Coconut source)
                if _coconut_match_check_2:  #390 (line in Coconut source)
                    settings = _coconut_match_set_name_settings  #390 (line in Coconut source)
                    authorities = _coconut_match_set_name_authorities  #390 (line in Coconut source)

                    return _coconut_tail_call_of(settings._replace)(  #390 (line in Coconut source)
                        settingsTLSContext=lambda: _ssl.create_default_context(  #391 (line in Coconut source)
                            cafile=fromMaybe("", authorities)))  #392 (line in Coconut source)






        if not _coconut_match_check_2:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _validating', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #386 (line in Coconut source)




@do  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
async def getConnectionToServer(conn: Connection) -> STM[SendRequest]:  #401 (line in Coconut source)
    """
    getConnectionToServer :: Connection -> STM ConnectionToServer
    -- waits until it's connected, and throws why it can't be
    """  #405 (line in Coconut source)
    state = await readTVar(conn.state)  #406 (line in Coconut source)
    _coconut_case_match_to_1 = state  #407 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #408 (line in Coconut source)
    if TYPE_CHECKING:  #408 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #408 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _NotReady):  #408 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _NotReady and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _NotReady, '_NotReady', 0)  #408 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #408 (line in Coconut source)
            _coconut_case_match_check_1 = True  #408 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #408 (line in Coconut source)
        return STM.__empty__()  #409 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #410 (line in Coconut source)
            _coconut_match_set_name_send = _coconut.unmatched  #410 (line in Coconut source)
            send = _coconut.unmatched  #410 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Ready):  #410 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Ready and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Ready, '_Ready', 1)  #410 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #410 (line in Coconut source)
                _coconut_match_set_name_send = _coconut_match_temp_29[0]  #410 (line in Coconut source)
                _coconut_case_match_check_1 = True  #410 (line in Coconut source)
        if _coconut_case_match_check_1:  #410 (line in Coconut source)
            send = _coconut_match_set_name_send  #410 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #410 (line in Coconut source)
            return STM.__pure__(send)  #411 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #412 (line in Coconut source)
            _coconut_match_set_name_why = _coconut.unmatched  #412 (line in Coconut source)
            why = _coconut.unmatched  #412 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Abandoned):  #412 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Abandoned and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Abandoned, '_Abandoned', 1)  #412 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #412 (line in Coconut source)
                _coconut_match_set_name_why = _coconut_match_temp_30[0]  #412 (line in Coconut source)
                _coconut_case_match_check_1 = True  #412 (line in Coconut source)
        if _coconut_case_match_check_1:  #412 (line in Coconut source)
            why = _coconut_match_set_name_why  #412 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #412 (line in Coconut source)
            return throwSTM(why)  #413 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #407 (line in Coconut source)
        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #407 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _NotReady) or _coconut.isinstance(_coconut_case_match_to_1, _Ready) or _coconut.isinstance(_coconut_case_match_to_1, _Abandoned):  #407 (line in Coconut source)
                _coconut.match_already_handled()  #407 (line in Coconut source)
            else:  #407 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #407 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #407 (line in Coconut source)
            assert not _coconut.isinstance(state, (_NotReady, _Ready, _Abandoned))  #407 (line in Coconut source)


@do  #416 (line in Coconut source)
@_coconut_lazy_annotated  #417 (line in Coconut source)
async def noteDisconnected(conn: Connection, send: SendRequest) -> STM[T.Any]:  #417 (line in Coconut source)
    """That this is of no use any more, which a call can know first."""  #418 (line in Coconut source)
    state = await readTVar(conn.state)  #419 (line in Coconut source)
    return (  #420 (line in Coconut source)
        writeTVar(conn.state, _NotReady())  #421 (line in Coconut source)
        if (_coconut.isinstance)(state, _Ready) and state.send is send  #422 (line in Coconut source)
        else STM.__pure__(()))  #423 (line in Coconut source)



@_coconut_tco  #427 (line in Coconut source)
def getOutboundCompression(conn: Connection) -> IO[Compression]:  #427 (line in Coconut source)
    """
    getOutboundCompression :: Connection -> IO (Maybe Compression)
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO(conn.outbound).__fmap__)(_coconut_partial(fromMaybe, noCompression))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOutboundCompression)  #427 (line in Coconut source)


@do  #434 (line in Coconut source)
@_coconut_lazy_annotated  #435 (line in Coconut source)
async def updateConnectionMeta(conn: Connection, headers: ResponseHeaders) -> STM[T.Any]:  #435 (line in Coconut source)
    """
    updateConnectionMeta :: Connection -> ResponseHeaders' HandledSynthesized -> IO ()
    -- notes what the server can read, when it says so for the first time
    """  #439 (line in Coconut source)
    before = await readTVar(conn.outbound)  #440 (line in Coconut source)
    accepted = headers.responseAcceptCompression  #441 (line in Coconut source)
    return (  #442 (line in Coconut source)
        writeTVar(  #443 (line in Coconut source)
            conn.outbound, Just(conn.connParams.connCompression.choose(accepted.x)))  #444 (line in Coconut source)
        if (isinstance)(before, Nothing) and (isinstance)(accepted, Just)  #446 (line in Coconut source)
        else STM.__pure__(()))  #447 (line in Coconut source)



__all__ = [  #451 (line in Coconut source)
    "Address",  #452 (line in Coconut source)
    "AnyReconnectDecision",  #453 (line in Coconut source)
    "closeConnection",  #454 (line in Coconut source)
    "Connection",  #455 (line in Coconut source)
    "ConnectionOutOfScope",  #456 (line in Coconut source)
    "ConnParams",  #457 (line in Coconut source)
    "defaultConnParams",  #458 (line in Coconut source)
    "dontReconnect",  #459 (line in Coconut source)
    "DontReconnect",  #460 (line in Coconut source)
    "DoReconnect",  #461 (line in Coconut source)
    "exponentialBackoff",  #462 (line in Coconut source)
    "getConnectionToServer",  #463 (line in Coconut source)
    "getOutboundCompression",  #464 (line in Coconut source)
    "NoServerValidation",  #465 (line in Coconut source)
    "noteDisconnected",  #466 (line in Coconut source)
    "openConnection",  #467 (line in Coconut source)
    "Reconnect",  #468 (line in Coconut source)
    "ReconnectPolicy",  #469 (line in Coconut source)
    "ReconnectTo",  #470 (line in Coconut source)
    "ReconnectToNew",  #471 (line in Coconut source)
    "ReconnectToOriginal",  #472 (line in Coconut source)
    "ReconnectToPrevious",  #473 (line in Coconut source)
    "Server",  #474 (line in Coconut source)
    "ServerInsecure",  #475 (line in Coconut source)
    "ServerSecure",  #476 (line in Coconut source)
    "ServerValidation",  #477 (line in Coconut source)
    "updateConnectionMeta",  #478 (line in Coconut source)
    "ValidateServer",  #479 (line in Coconut source)
    "withConnection"]  #480 (line in Coconut source)
