#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6d39145

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/Transport/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Transport (the network-transport package): messages between end
points, wherever they are. An end point has any number of light connections to
others, and one queue for everything that arrives.

    from prelude import *
    from prelude.Network.Transport import defaultConnectHints, Received, ReliableOrdered
    from prelude.Network.Transport.InMemory import createTransport

    @do
    async def example() -> IO[Unit]:
        transport = await createTransport
        here = fromRight(None, await transport.newEndPoint)
        there = fromRight(None, await transport.newEndPoint)
        to_there = fromRight(None, await here.connect(
            there.address, ReliableOrdered(), defaultConnectHints
        ))
        await to_there.send([b"hello"])
        await there.receive            # ConnectionOpened(...)
        return there.receive.__bind__(print)    # Received(1, [b'hello'])

Network.Transport.InMemory has end points in one program, and
Network.Transport.TCP has them in any. These have no Haskell on the other side:
Control.Distributed.Process is what they're for.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.classes import pure  #29 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)


@deriving(Ord)  #35 (line in Coconut source)
class EndPointAddress(_coconut.NamedTuple("EndPointAddress", [("endPointAddressToByteString", 'bytes')])):  #36 (line in Coconut source)
    """
    newtype EndPointAddress = EndPointAddress {endPointAddressToByteString :: ByteString}
    """  #39 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('endPointAddressToByteString',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        endPointAddressToByteString: bytes  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (endPointAddressToByteString,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __show__(self) -> str:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.endPointAddressToByteString.decode)("latin-1")  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('endPointAddressToByteString',))  #41 (line in Coconut source)

@deriving(Ord)  #44 (line in Coconut source)
class MulticastAddress(_coconut.NamedTuple("MulticastAddress", [("multicastAddressToByteString", 'bytes')])):  #45 (line in Coconut source)
    """
    newtype MulticastAddress = MulticastAddress {multicastAddressToByteString :: ByteString}
    """  #48 (line in Coconut source)


    #: type ConnectionId = Word64
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('multicastAddressToByteString',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        multicastAddressToByteString: bytes  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (multicastAddressToByteString,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('multicastAddressToByteString',))  #45 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    ConnectionId = _coconut.TypeAliasType("ConnectionId", 'int')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    ConnectionId = _coconut_type_alias('ConnectionId', 'int', _coconut.globals())  #52 (line in Coconut source)



class _coconut_union_Reliability(_coconut.union_base):  #55 (line in Coconut source)
    """
    data Reliability = ReliableOrdered | ReliableUnordered | Unreliable
    """  #58 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReliableOrdered], _coconut.typing.Type[ReliableUnordered], _coconut.typing.Type[Unreliable]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Reliability]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('ReliableOrdered', 'ReliableUnordered', 'Unreliable')  #55 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Reliability = _coconut.class_named(_coconut_py_str('Reliability'))(_coconut_union_Reliability)  #55 (line in Coconut source)
class ReliableOrdered(_coconut_union_Reliability, _coconut.collections.namedtuple("ReliableOrdered", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class ReliableUnordered(_coconut_union_Reliability, _coconut.collections.namedtuple("ReliableUnordered", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class Unreliable(_coconut_union_Reliability, _coconut.collections.namedtuple("Unreliable", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)



if TYPE_CHECKING:  #55 (line in Coconut source)
    Reliability: _coconut.typing.TypeAlias = ReliableOrdered | ReliableUnordered | Unreliable  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_Reliability.__union_variants__ = (ReliableOrdered, ReliableUnordered, Unreliable)  #55 (line in Coconut source)
    _coconut_union_Reliability.__union__ = _coconut_union_Reliability  #55 (line in Coconut source)
    Reliability = _coconut_union_Reliability  #55 (line in Coconut source)

class ConnectHints(_coconut.NamedTuple("ConnectHints", [("connectTimeout", 'Maybe[int]')])):  #64 (line in Coconut source)
    """
    data ConnectHints = ConnectHints {connectTimeout :: Maybe Int}
    -- how long to try to connect for, in microseconds
    """  #68 (line in Coconut source)


    #: defaultConnectHints :: ConnectHints
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('connectTimeout',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        connectTimeout: Maybe[int]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectTimeout,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    def __new__(cls, connectTimeout: Maybe[int]=nothing):  #64 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectTimeout,))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #64 (line in Coconut source)
        _field_defaults = {"connectTimeout": __new__.__defaults__[0]}  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectTimeout',))  #64 (line in Coconut source)

defaultConnectHints = ConnectHints()  #72 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #75 (line in Coconut source)
class TransportError(Exception, _coconut.typing.Generic[_coconut_typevar_E_0]):  #75 (line in Coconut source)
    """
    data TransportError error = TransportError error String
    -- what went wrong, and a description, which doesn't count when two are
    --  compared. These are values, unless somebody throws them.
    """  #80 (line in Coconut source)

    def __init__(self, error: _coconut_typevar_E_0, description: str="") -> None:  #82 (line in Coconut source)
        super().__init__(error, description)  #83 (line in Coconut source)
        self.error = error  # NOQA (initialization)  #84 (line in Coconut source)
        self.description = description  # NOQA (initialization)  #85 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #87 (line in Coconut source)
        return (_coconut.isinstance)(other, TransportError) and self.error == other.error  #88 (line in Coconut source)


    def __hash__(self) -> int:  #90 (line in Coconut source)
        return hash(self.error)  #90 (line in Coconut source)


    def __str__(self) -> str:  #92 (line in Coconut source)
        return f"{self.error!r}: {self.description}"  #92 (line in Coconut source)


    def __reduce__(self) -> T.Any:  #94 (line in Coconut source)
        return (type(self), self.args)  #94 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

class _coconut_union_NewEndPointErrorCode(_coconut.union_base):  #97 (line in Coconut source)
    """
    data NewEndPointErrorCode = NewEndPointInsufficientResources | NewEndPointFailed
    """  #100 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NewEndPointInsufficientResources], _coconut.typing.Type[NewEndPointFailed]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NewEndPointErrorCode]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('NewEndPointInsufficientResources', 'NewEndPointFailed')  #97 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NewEndPointErrorCode = _coconut.class_named(_coconut_py_str('NewEndPointErrorCode'))(_coconut_union_NewEndPointErrorCode)  #97 (line in Coconut source)
class NewEndPointInsufficientResources(_coconut_union_NewEndPointErrorCode, _coconut.collections.namedtuple("NewEndPointInsufficientResources", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

class NewEndPointFailed(_coconut_union_NewEndPointErrorCode, _coconut.collections.namedtuple("NewEndPointFailed", ()), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    NewEndPointErrorCode: _coconut.typing.TypeAlias = NewEndPointInsufficientResources | NewEndPointFailed  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_NewEndPointErrorCode.__union_variants__ = (NewEndPointInsufficientResources, NewEndPointFailed)  #97 (line in Coconut source)
    _coconut_union_NewEndPointErrorCode.__union__ = _coconut_union_NewEndPointErrorCode  #97 (line in Coconut source)
    NewEndPointErrorCode = _coconut_union_NewEndPointErrorCode  #97 (line in Coconut source)

class _coconut_union_ConnectErrorCode(_coconut.union_base):  #105 (line in Coconut source)
    """
    data ConnectErrorCode = ConnectNotFound | ConnectInsufficientResources
                          | ConnectTimeout | ConnectFailed
    """  #109 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ConnectNotFound], _coconut.typing.Type[ConnectInsufficientResources], _coconut.typing.Type[ConnectTimeout], _coconut.typing.Type[ConnectFailed]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConnectErrorCode]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('ConnectNotFound', 'ConnectInsufficientResources', 'ConnectTimeout', 'ConnectFailed')  #105 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ConnectErrorCode = _coconut.class_named(_coconut_py_str('ConnectErrorCode'))(_coconut_union_ConnectErrorCode)  #105 (line in Coconut source)
class ConnectNotFound(_coconut_union_ConnectErrorCode, _coconut.collections.namedtuple("ConnectNotFound", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

class ConnectInsufficientResources(_coconut_union_ConnectErrorCode, _coconut.collections.namedtuple("ConnectInsufficientResources", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class ConnectTimeout(_coconut_union_ConnectErrorCode, _coconut.collections.namedtuple("ConnectTimeout", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class ConnectFailed(_coconut_union_ConnectErrorCode, _coconut.collections.namedtuple("ConnectFailed", ()), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ()  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)



if TYPE_CHECKING:  #105 (line in Coconut source)
    ConnectErrorCode: _coconut.typing.TypeAlias = ConnectNotFound | ConnectInsufficientResources | ConnectTimeout | ConnectFailed  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_ConnectErrorCode.__union_variants__ = (ConnectNotFound, ConnectInsufficientResources, ConnectTimeout, ConnectFailed)  #105 (line in Coconut source)
    _coconut_union_ConnectErrorCode.__union__ = _coconut_union_ConnectErrorCode  #105 (line in Coconut source)
    ConnectErrorCode = _coconut_union_ConnectErrorCode  #105 (line in Coconut source)

class _coconut_union_NewMulticastGroupErrorCode(_coconut.union_base):  #116 (line in Coconut source)
    """
    data NewMulticastGroupErrorCode = NewMulticastGroupInsufficientResources
                                    | NewMulticastGroupFailed | NewMulticastGroupUnsupported
    """  #120 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NewMulticastGroupInsufficientResources], _coconut.typing.Type[NewMulticastGroupFailed], _coconut.typing.Type[NewMulticastGroupUnsupported]], ...]]'  #116 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NewMulticastGroupErrorCode]]'  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_union_variants = ('NewMulticastGroupInsufficientResources', 'NewMulticastGroupFailed', 'NewMulticastGroupUnsupported')  #116 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NewMulticastGroupErrorCode = _coconut.class_named(_coconut_py_str('NewMulticastGroupErrorCode'))(_coconut_union_NewMulticastGroupErrorCode)  #116 (line in Coconut source)
class NewMulticastGroupInsufficientResources(_coconut_union_NewMulticastGroupErrorCode, _coconut.collections.namedtuple("NewMulticastGroupInsufficientResources", ()), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ()  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

class NewMulticastGroupFailed(_coconut_union_NewMulticastGroupErrorCode, _coconut.collections.namedtuple("NewMulticastGroupFailed", ()), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class NewMulticastGroupUnsupported(_coconut_union_NewMulticastGroupErrorCode, _coconut.collections.namedtuple("NewMulticastGroupUnsupported", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)



if TYPE_CHECKING:  #116 (line in Coconut source)
    NewMulticastGroupErrorCode: _coconut.typing.TypeAlias = NewMulticastGroupInsufficientResources | NewMulticastGroupFailed | NewMulticastGroupUnsupported  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _coconut_union_NewMulticastGroupErrorCode.__union_variants__ = (NewMulticastGroupInsufficientResources, NewMulticastGroupFailed, NewMulticastGroupUnsupported)  #116 (line in Coconut source)
    _coconut_union_NewMulticastGroupErrorCode.__union__ = _coconut_union_NewMulticastGroupErrorCode  #116 (line in Coconut source)
    NewMulticastGroupErrorCode = _coconut_union_NewMulticastGroupErrorCode  #116 (line in Coconut source)

class _coconut_union_ResolveMulticastGroupErrorCode(_coconut.union_base):  #126 (line in Coconut source)
    """
    data ResolveMulticastGroupErrorCode = ResolveMulticastGroupNotFound
                                        | ResolveMulticastGroupFailed | ResolveMulticastGroupUnsupported
    """  #130 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResolveMulticastGroupNotFound], _coconut.typing.Type[ResolveMulticastGroupFailed], _coconut.typing.Type[ResolveMulticastGroupUnsupported]], ...]]'  #126 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResolveMulticastGroupErrorCode]]'  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        _coconut_union_variants = ('ResolveMulticastGroupNotFound', 'ResolveMulticastGroupFailed', 'ResolveMulticastGroupUnsupported')  #126 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResolveMulticastGroupErrorCode = _coconut.class_named(_coconut_py_str('ResolveMulticastGroupErrorCode'))(_coconut_union_ResolveMulticastGroupErrorCode)  #126 (line in Coconut source)
class ResolveMulticastGroupNotFound(_coconut_union_ResolveMulticastGroupErrorCode, _coconut.collections.namedtuple("ResolveMulticastGroupNotFound", ()), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ()  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

class ResolveMulticastGroupFailed(_coconut_union_ResolveMulticastGroupErrorCode, _coconut.collections.namedtuple("ResolveMulticastGroupFailed", ()), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ()  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

class ResolveMulticastGroupUnsupported(_coconut_union_ResolveMulticastGroupErrorCode, _coconut.collections.namedtuple("ResolveMulticastGroupUnsupported", ()), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ()  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    ResolveMulticastGroupErrorCode: _coconut.typing.TypeAlias = ResolveMulticastGroupNotFound | ResolveMulticastGroupFailed | ResolveMulticastGroupUnsupported  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    _coconut_union_ResolveMulticastGroupErrorCode.__union_variants__ = (ResolveMulticastGroupNotFound, ResolveMulticastGroupFailed, ResolveMulticastGroupUnsupported)  #126 (line in Coconut source)
    _coconut_union_ResolveMulticastGroupErrorCode.__union__ = _coconut_union_ResolveMulticastGroupErrorCode  #126 (line in Coconut source)
    ResolveMulticastGroupErrorCode = _coconut_union_ResolveMulticastGroupErrorCode  #126 (line in Coconut source)

class _coconut_union_SendErrorCode(_coconut.union_base):  #136 (line in Coconut source)
    """
    data SendErrorCode = SendClosed | SendFailed
    -- the connection was closed, or something else went wrong
    """  #140 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SendClosed], _coconut.typing.Type[SendFailed]], ...]]'  #136 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SendErrorCode]]'  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        _coconut_union_variants = ('SendClosed', 'SendFailed')  #136 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SendErrorCode = _coconut.class_named(_coconut_py_str('SendErrorCode'))(_coconut_union_SendErrorCode)  #136 (line in Coconut source)
class SendClosed(_coconut_union_SendErrorCode, _coconut.collections.namedtuple("SendClosed", ()), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ()  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)

class SendFailed(_coconut_union_SendErrorCode, _coconut.collections.namedtuple("SendFailed", ()), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)



if TYPE_CHECKING:  #136 (line in Coconut source)
    SendErrorCode: _coconut.typing.TypeAlias = SendClosed | SendFailed  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    _coconut_union_SendErrorCode.__union_variants__ = (SendClosed, SendFailed)  #136 (line in Coconut source)
    _coconut_union_SendErrorCode.__union__ = _coconut_union_SendErrorCode  #136 (line in Coconut source)
    SendErrorCode = _coconut_union_SendErrorCode  #136 (line in Coconut source)

class _coconut_union_EventErrorCode(_coconut.union_base):  #145 (line in Coconut source)
    """
    data EventErrorCode = EventEndPointFailed | EventTransportFailed
                        | EventConnectionLost EndPointAddress
    -- connections to and from another end point are lost together: after an
    --  EventConnectionLost, none of the old ones can be used
    """  #151 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EventEndPointFailed], _coconut.typing.Type[EventTransportFailed], _coconut.typing.Type[EventConnectionLost]], ...]]'  #145 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EventErrorCode]]'  #145 (line in Coconut source)
    else:  #145 (line in Coconut source)
        _coconut_union_variants = ('EventEndPointFailed', 'EventTransportFailed', 'EventConnectionLost')  #145 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EventErrorCode = _coconut.class_named(_coconut_py_str('EventErrorCode'))(_coconut_union_EventErrorCode)  #145 (line in Coconut source)
class EventEndPointFailed(_coconut_union_EventErrorCode, _coconut.collections.namedtuple("EventEndPointFailed", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class EventTransportFailed(_coconut_union_EventErrorCode, _coconut.collections.namedtuple("EventTransportFailed", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class EventConnectionLost(_coconut_union_EventErrorCode, _coconut.NamedTuple("EventConnectionLost", [("address", 'EndPointAddress')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('address',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        address: EndPointAddress  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address',))  #154 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    EventErrorCode: _coconut.typing.TypeAlias = EventEndPointFailed | EventTransportFailed | EventConnectionLost  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    _coconut_union_EventErrorCode.__union_variants__ = (EventEndPointFailed, EventTransportFailed, EventConnectionLost)  #145 (line in Coconut source)
    _coconut_union_EventErrorCode.__union__ = _coconut_union_EventErrorCode  #145 (line in Coconut source)
    EventErrorCode = _coconut_union_EventErrorCode  #145 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #157 (line in Coconut source)
    """
    data Event = Received ConnectionId [ByteString] | ConnectionClosed ConnectionId
               | ConnectionOpened ConnectionId Reliability EndPointAddress
               | ReceivedMulticast MulticastAddress [ByteString]
               | EndPointClosed | ErrorEvent (TransportError EventErrorCode)
    """  #163 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Received], _coconut.typing.Type[ConnectionClosed], _coconut.typing.Type[ConnectionOpened], _coconut.typing.Type[ReceivedMulticast], _coconut.typing.Type[EndPointClosed], _coconut.typing.Type[ErrorEvent]], ...]]'  #157 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #157 (line in Coconut source)
    else:  #157 (line in Coconut source)
        _coconut_union_variants = ('Received', 'ConnectionClosed', 'ConnectionOpened', 'ReceivedMulticast', 'EndPointClosed', 'ErrorEvent')  #157 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Event = _coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #157 (line in Coconut source)
class Received(_coconut_union_Event, _coconut.NamedTuple("Received", [("connection", 'ConnectionId'), ("payload", '_coconut.typing.Sequence[bytes]')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('connection', 'payload')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        connection: ConnectionId  #164 (line in Coconut source)
        payload: _coconut.typing.Sequence[bytes]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connection, payload,) = _coconut.data_field_getters(2)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connection', 'payload'))  #164 (line in Coconut source)
class ConnectionClosed(_coconut_union_Event, _coconut.NamedTuple("ConnectionClosed", [("connection", 'ConnectionId')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('connection',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        connection: ConnectionId  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connection,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connection',))  #165 (line in Coconut source)

class ConnectionOpened(_coconut_union_Event, _coconut.NamedTuple("ConnectionOpened", [("connection", 'ConnectionId'), ("reliability", 'Reliability'), ("address", 'EndPointAddress')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('connection', 'reliability', 'address')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        connection: ConnectionId  #167 (line in Coconut source)
        reliability: Reliability  #167 (line in Coconut source)
        address: EndPointAddress  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connection, reliability, address,) = _coconut.data_field_getters(3)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connection', 'reliability', 'address'))  #167 (line in Coconut source)

class ReceivedMulticast(_coconut_union_Event, _coconut.NamedTuple("ReceivedMulticast", [("group", 'MulticastAddress'), ("payload", '_coconut.typing.Sequence[bytes]')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('group', 'payload')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        group: MulticastAddress  #173 (line in Coconut source)
        payload: _coconut.typing.Sequence[bytes]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (group, payload,) = _coconut.data_field_getters(2)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('group', 'payload'))  #173 (line in Coconut source)
class EndPointClosed(_coconut_union_Event, _coconut.collections.namedtuple("EndPointClosed", ()), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ()  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

class ErrorEvent(_coconut_union_Event, _coconut.NamedTuple("ErrorEvent", [("error", 'TransportError[EventErrorCode]')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('error',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        error: TransportError[EventErrorCode]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #175 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    Event: _coconut.typing.TypeAlias = Received | ConnectionClosed | ConnectionOpened | ReceivedMulticast | EndPointClosed | ErrorEvent  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (Received, ConnectionClosed, ConnectionOpened, ReceivedMulticast, EndPointClosed, ErrorEvent)  #157 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #157 (line in Coconut source)
    Event = _coconut_union_Event  #157 (line in Coconut source)

class Connection(_coconut.NamedTuple("Connection", [("send", '_coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], IO[Either[TransportError[SendErrorCode], Unit]]]'), ("close", 'IO[Unit]')])):  #178 (line in Coconut source)
    """
    data Connection = Connection {send :: [ByteString] -> IO (Either (TransportError SendErrorCode) ()),
                                  close :: IO ()}
    """  #185 (line in Coconut source)

    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('send', 'close')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        send: _coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], IO[Either[TransportError[SendErrorCode], Unit]]]  #178 (line in Coconut source)
        close: IO[Unit]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (send, close,) = _coconut.data_field_getters(2)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)

    def __repr__(self) -> str:  #187 (line in Coconut source)
        return "<Connection>"  #187 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('send', 'close'))  #187 (line in Coconut source)

class MulticastGroup(_coconut.NamedTuple("MulticastGroup", [("multicastAddress", 'MulticastAddress'), ("deleteMulticastGroup", 'IO[Unit]'), ("maxMsgSize", 'Maybe[int]'), ("multicastSend", '_coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], IO[Unit]]'), ("multicastSubscribe", 'IO[Unit]'), ("multicastUnsubscribe", 'IO[Unit]'), ("multicastClose", 'IO[Unit]')])):  #190 (line in Coconut source)
    """
    data MulticastGroup
    """  #201 (line in Coconut source)

    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('multicastAddress', 'deleteMulticastGroup', 'maxMsgSize', 'multicastSend', 'multicastSubscribe', 'multicastUnsubscribe', 'multicastClose')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        multicastAddress: MulticastAddress  #190 (line in Coconut source)
        deleteMulticastGroup: IO[Unit]  #190 (line in Coconut source)
        maxMsgSize: Maybe[int]  #190 (line in Coconut source)
        multicastSend: _coconut.typing.Callable[[_coconut.typing.Sequence[bytes]], IO[Unit]]  #190 (line in Coconut source)
        multicastSubscribe: IO[Unit]  #190 (line in Coconut source)
        multicastUnsubscribe: IO[Unit]  #190 (line in Coconut source)
        multicastClose: IO[Unit]  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (multicastAddress, deleteMulticastGroup, maxMsgSize, multicastSend, multicastSubscribe, multicastUnsubscribe, multicastClose,) = _coconut.data_field_getters(7)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

    def __repr__(self) -> str:  #203 (line in Coconut source)
        return f"<MulticastGroup {self.multicastAddress}>"  #203 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('multicastAddress', 'deleteMulticastGroup', 'maxMsgSize', 'multicastSend', 'multicastSubscribe', 'multicastUnsubscribe', 'multicastClose'))  #203 (line in Coconut source)

class EndPoint(_coconut.NamedTuple("EndPoint", [("receive", 'IO[Event]'), ("address", 'EndPointAddress'), ("connect", '_coconut.typing.Callable[[EndPointAddress, Reliability, ConnectHints], IO[Either[TransportError[ConnectErrorCode], Connection]]]'), ("closeEndPoint", 'IO[Unit]'), ("newMulticastGroup", 'IO[Either[TransportError[NewMulticastGroupErrorCode], MulticastGroup]]'), ("resolveMulticastGroup", '_coconut.typing.Callable[[MulticastAddress], IO[Either[TransportError[ResolveMulticastGroupErrorCode], MulticastGroup]]]')])):  # type: ignore  #206 (line in Coconut source)
    """
    data EndPoint = EndPoint {receive :: IO Event, address :: EndPointAddress, connect :: ..., ...}
    """  #220 (line in Coconut source)

    __slots__ = ()  # type: ignore  #206 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #206 (line in Coconut source)
    __match_args__ = ('receive', 'address', 'connect', 'closeEndPoint', 'newMulticastGroup', 'resolveMulticastGroup')  # type: ignore  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # type: ignore  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # type: ignore  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # type: ignore  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # type: ignore  #206 (line in Coconut source)
    def __eq__(self, other):  # type: ignore  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # type: ignore  #206 (line in Coconut source)
    def __hash__(self):  # type: ignore  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # type: ignore  #206 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #206 (line in Coconut source)
        receive: IO[Event]  # type: ignore  #206 (line in Coconut source)
        address: EndPointAddress  # type: ignore  #206 (line in Coconut source)
        connect: _coconut.typing.Callable[[EndPointAddress, Reliability, ConnectHints], IO[Either[TransportError[ConnectErrorCode], Connection]]]  # type: ignore  #206 (line in Coconut source)
        closeEndPoint: IO[Unit]  # type: ignore  #206 (line in Coconut source)
        newMulticastGroup: IO[Either[TransportError[NewMulticastGroupErrorCode], MulticastGroup]]  # type: ignore  #206 (line in Coconut source)
        resolveMulticastGroup: _coconut.typing.Callable[[MulticastAddress], IO[Either[TransportError[ResolveMulticastGroupErrorCode], MulticastGroup]]]  # type: ignore  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #206 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receive, address, connect, closeEndPoint, newMulticastGroup, resolveMulticastGroup,) = _coconut.data_field_getters(6)  # type: ignore  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #206 (line in Coconut source)
    def __new__(cls, receive: IO[Event], address: EndPointAddress, connect: _coconut.typing.Callable[[EndPointAddress, Reliability, ConnectHints], IO[Either[TransportError[ConnectErrorCode], Connection]]], closeEndPoint: IO[Unit], newMulticastGroup: IO[Either[TransportError[NewMulticastGroupErrorCode], MulticastGroup]]=pure(Left(TransportError(NewMulticastGroupUnsupported(), "Multicast not supported"))), resolveMulticastGroup: _coconut.typing.Callable[[MulticastAddress], IO[Either[TransportError[ResolveMulticastGroupErrorCode], MulticastGroup]]]=const(pure(Left(TransportError(ResolveMulticastGroupUnsupported(), "Multicast not supported"))))):  # type: ignore  #206 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (receive, address, connect, closeEndPoint, newMulticastGroup, resolveMulticastGroup))  # type: ignore  #206 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #206 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  # type: ignore  #206 (line in Coconut source)
        _field_defaults = {"newMulticastGroup": __new__.__defaults__[0], "resolveMulticastGroup": __new__.__defaults__[1]}  # type: ignore  #206 (line in Coconut source)

    def __repr__(self) -> str:  #222 (line in Coconut source)
        return f"<EndPoint {self.address.__show__()}>"  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receive', 'address', 'connect', 'closeEndPoint', 'newMulticastGroup', 'resolveMulticastGroup'))  #222 (line in Coconut source)

class Transport(_coconut.NamedTuple("Transport", [("newEndPoint", 'IO[Either[TransportError[NewEndPointErrorCode], EndPoint]]'), ("closeTransport", 'IO[Unit]')])):  #225 (line in Coconut source)
    """
    data Transport = Transport {newEndPoint :: IO (Either (TransportError NewEndPointErrorCode) EndPoint),
                                closeTransport :: IO ()}
    """  #232 (line in Coconut source)

    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('newEndPoint', 'closeTransport')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        newEndPoint: IO[Either[TransportError[NewEndPointErrorCode], EndPoint]]  #225 (line in Coconut source)
        closeTransport: IO[Unit]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newEndPoint, closeTransport,) = _coconut.data_field_getters(2)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)

    def __repr__(self) -> str:  #234 (line in Coconut source)
        return "<Transport>"  #234 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newEndPoint', 'closeTransport'))  #234 (line in Coconut source)

__all__ = [  #237 (line in Coconut source)
    "EndPointAddress",  #238 (line in Coconut source)
    "MulticastAddress",  #239 (line in Coconut source)
    "ConnectionId",  #240 (line in Coconut source)
    "Reliability",  #241 (line in Coconut source)
    "ReliableOrdered",  #242 (line in Coconut source)
    "ReliableUnordered",  #243 (line in Coconut source)
    "Unreliable",  #244 (line in Coconut source)
    "ConnectHints",  #245 (line in Coconut source)
    "defaultConnectHints",  #246 (line in Coconut source)
    "TransportError",  #247 (line in Coconut source)
    "NewEndPointErrorCode",  #248 (line in Coconut source)
    "NewEndPointInsufficientResources",  #249 (line in Coconut source)
    "NewEndPointFailed",  #250 (line in Coconut source)
    "ConnectErrorCode",  #251 (line in Coconut source)
    "ConnectNotFound",  #252 (line in Coconut source)
    "ConnectInsufficientResources",  #253 (line in Coconut source)
    "ConnectTimeout",  #254 (line in Coconut source)
    "ConnectFailed",  #255 (line in Coconut source)
    "NewMulticastGroupErrorCode",  #256 (line in Coconut source)
    "NewMulticastGroupInsufficientResources",  #257 (line in Coconut source)
    "NewMulticastGroupFailed",  #258 (line in Coconut source)
    "NewMulticastGroupUnsupported",  #259 (line in Coconut source)
    "ResolveMulticastGroupErrorCode",  #260 (line in Coconut source)
    "ResolveMulticastGroupNotFound",  #261 (line in Coconut source)
    "ResolveMulticastGroupFailed",  #262 (line in Coconut source)
    "ResolveMulticastGroupUnsupported",  #263 (line in Coconut source)
    "SendErrorCode",  #264 (line in Coconut source)
    "SendClosed",  #265 (line in Coconut source)
    "SendFailed",  #266 (line in Coconut source)
    "EventErrorCode",  #267 (line in Coconut source)
    "EventEndPointFailed",  #268 (line in Coconut source)
    "EventTransportFailed",  #269 (line in Coconut source)
    "EventConnectionLost",  #270 (line in Coconut source)
    "Event",  #271 (line in Coconut source)
    "Received",  #272 (line in Coconut source)
    "ConnectionClosed",  #273 (line in Coconut source)
    "ConnectionOpened",  #274 (line in Coconut source)
    "ReceivedMulticast",  #275 (line in Coconut source)
    "EndPointClosed",  #276 (line in Coconut source)
    "ErrorEvent",  #277 (line in Coconut source)
    "Connection",  #278 (line in Coconut source)
    "MulticastGroup",  #279 (line in Coconut source)
    "EndPoint",  #280 (line in Coconut source)
    "Transport"]  #281 (line in Coconut source)
