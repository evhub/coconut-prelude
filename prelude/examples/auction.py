#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb66a8dec

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/auction.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
An auction over gRPC: a server that takes bids, and clients that make them or
watch how high they go. Whoever bids doesn't have to be a Coconut program, for
`python -m prelude.examples.auction proto` writes what other languages need.

    python -m prelude.examples.auction serve
    python -m prelude.examples.auction sell "a clock" 60
    python -m prelude.examples.auction watch "a clock"
    python -m prelude.examples.auction bid "a clock" 20 Ann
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



import sys  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude import do  #15 (line in Coconut source)
from prelude import Either  #15 (line in Coconut source)
from prelude import either  #15 (line in Coconut source)
from prelude import IO  #15 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Left  #15 (line in Coconut source)
from prelude import Maybe  #15 (line in Coconut source)
from prelude import Right  #15 (line in Coconut source)
from prelude import Unit  #15 (line in Coconut source)
from prelude import nothing  #15 (line in Coconut source)
from prelude import pure  #15 (line in Coconut source)
from prelude import unIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #29 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #29 (line in Coconut source)
from prelude.Control.Exception import throwIO  #30 (line in Coconut source)
from prelude.Control.Exception import try_  #30 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #31 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #31 (line in Coconut source)
from prelude.Control.Monad.STM import check  #31 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #31 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #31 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #34 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import putStrLn  #35 (line in Coconut source)
from prelude.Network.GRPC.Client import Address  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import Connection  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import ServerInsecure  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import defaultConnParams  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import nonStreaming  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import serverStreaming  #36 (line in Coconut source)
from prelude.Network.GRPC.Client import withConnection  #36 (line in Coconut source)
from prelude.Network.GRPC.Common import AnyNextElem  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcAlreadyExists  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcError  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcException  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcFailedPrecondition  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcNotFound  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import NextElem  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import NoNextElem  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import Protobuf  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import ServerStreaming  #45 (line in Coconut source)
from prelude.Network.GRPC.Common import defaultHTTP2Settings  #45 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import whileNext_  #58 (line in Coconut source)
import prelude.Network.GRPC.Server as GRPC  #59 (line in Coconut source)
from prelude.Network.HTTP2.Server import Server  #60 (line in Coconut source)
from prelude.Proto3.Suite.Class import definitions  #61 (line in Coconut source)
from prelude.Proto3.Suite.DotProto import packageFromDefs  #62 (line in Coconut source)
from prelude.Proto3.Suite.DotProto import toProtoFileDef  #62 (line in Coconut source)


# What clients and the server say to each other:


class Sale(_coconut.NamedTuple("Sale", [("thing", 'str'), ("seconds", 'float')])):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('thing', 'seconds')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        thing: str  #68 (line in Coconut source)
        seconds: float  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thing, seconds,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    def __new__(cls, thing: str="", seconds: float=60.0):  #68 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (thing, seconds))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #68 (line in Coconut source)
        _field_defaults = {"thing": __new__.__defaults__[0], "seconds": __new__.__defaults__[1]}  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thing', 'seconds'))  #68 (line in Coconut source)
class Offer(_coconut.NamedTuple("Offer", [("thing", 'str'), ("bidder", 'str'), ("amount", 'int')])):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('thing', 'bidder', 'amount')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        thing: str  #69 (line in Coconut source)
        bidder: str  #69 (line in Coconut source)
        amount: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thing, bidder, amount,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    def __new__(cls, thing: str="", bidder: str="", amount: int=0):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (thing, bidder, amount))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #69 (line in Coconut source)
        _field_defaults = {"thing": __new__.__defaults__[0], "bidder": __new__.__defaults__[1], "amount": __new__.__defaults__[2]}  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thing', 'bidder', 'amount'))  #69 (line in Coconut source)
class Lot(_coconut.NamedTuple("Lot", [("thing", 'str'), ("bidder", 'str'), ("amount", 'int'), ("isSold", 'bool')])):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('thing', 'bidder', 'amount', 'isSold')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        thing: str  #70 (line in Coconut source)
        bidder: str  #70 (line in Coconut source)
        amount: int  #70 (line in Coconut source)
        isSold: bool  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thing, bidder, amount, isSold,) = _coconut.data_field_getters(4)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    def __new__(cls, thing: str="", bidder: str="", amount: int=0, isSold: bool=False):  #70 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (thing, bidder, amount, isSold))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #70 (line in Coconut source)
        _field_defaults = {"thing": __new__.__defaults__[0], "bidder": __new__.__defaults__[1], "amount": __new__.__defaults__[2], "isSold": __new__.__defaults__[3]}  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thing', 'bidder', 'amount', 'isSold'))  #70 (line in Coconut source)
class Thing(_coconut.NamedTuple("Thing", [("name", 'str')])):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('name',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        name: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls, name: str=""):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name,))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #71 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0]}  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #71 (line in Coconut source)

sell = Protobuf("auction.Auction", "Sell", Sale, Lot)  #73 (line in Coconut source)
bid = Protobuf("auction.Auction", "Bid", Offer, Lot)  #74 (line in Coconut source)
watch = Protobuf("auction.Auction", "Watch", Thing, Lot, ServerStreaming())  #75 (line in Coconut source)

_SERVICE = """service Auction {
  rpc Sell (Sale) returns (Lot);
  rpc Bid (Offer) returns (Lot);
  rpc Watch (Thing) returns (stream Lot);
}
"""  #82 (line in Coconut source)


def proto_file() -> str:  #85 (line in Coconut source)
    """The same as a .proto file, which has the types' definitions from above."""  #86 (line in Coconut source)
    return toProtoFileDef(packageFromDefs("auction", [  #87 (line in Coconut source)
        *definitions(Sale), *definitions(Offer), *definitions(Lot), *definitions(Thing)  #88 (line in Coconut source)
        ])) + _SERVICE  #89 (line in Coconut source)


# The server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proto_file)  #85 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    Lots = _coconut.TypeAliasType("Lots", 'T.Mapping[str, Lot]')  # type: _coconut.typing.TypeAlias  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    Lots = _coconut_type_alias('Lots', 'T.Mapping[str, Lot]', _coconut.globals())  #95 (line in Coconut source)



@_coconut_tco  #98 (line in Coconut source)
def refused(err: GrpcError, why: str) -> Either[GrpcException, T.Any]:  #98 (line in Coconut source)
    return _coconut_tail_call_of(Left)(GrpcException(err, Just(why)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refused)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def find(lots: Lots, thing: str) -> Either[GrpcException, Lot]:  #102 (line in Coconut source)
    if thing in lots:  #103 (line in Coconut source)
        return _coconut_tail_call_of(Right)(lots[thing])  #103 (line in Coconut source)
    return _coconut_tail_call_of(refused)(GrpcNotFound(), f"nobody sells {thing}")  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #102 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def with_sale(lots: Lots, sale: Sale) -> Either[GrpcException, Lot]:  #108 (line in Coconut source)
    if sale.thing in lots and not lots[sale.thing].isSold:  #110 (line in Coconut source)
        return _coconut_tail_call_of(refused)(GrpcAlreadyExists(), f"{sale.thing} is for sale already")  #109 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Lot(sale.thing))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_sale)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def with_bid(lots: Lots, offer: Offer) -> Either[GrpcException, Lot]:  #115 (line in Coconut source)
    found = find(lots, offer.thing)  #116 (line in Coconut source)
    _coconut_case_match_to_0 = found  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #118 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #118 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #118 (line in Coconut source)
            _coconut_match_set_name_lot = _coconut.unmatched  #118 (line in Coconut source)
            lot = _coconut.unmatched  #118 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #118 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #118 (line in Coconut source)
                _coconut_match_set_name_lot = _coconut_match_temp_0[0]  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0:  #118 (line in Coconut source)
            lot = _coconut_match_set_name_lot  #118 (line in Coconut source)
        if _coconut_case_match_check_0 and not (lot.isSold):  #118 (line in Coconut source)
            _coconut_case_match_check_0 = False  #118 (line in Coconut source)
            if not TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #118 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            assert lot.isSold  #118 (line in Coconut source)
        return _coconut_tail_call_of(refused)(GrpcFailedPrecondition(), f"{lot.bidder or 'nobody'} got it")  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
                _coconut_match_set_name_lot = _coconut.unmatched  #120 (line in Coconut source)
                lot = _coconut.unmatched  #120 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #120 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #120 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #120 (line in Coconut source)
                    _coconut_match_set_name_lot = _coconut_match_temp_1[0]  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_case_match_check_0:  #120 (line in Coconut source)
                lot = _coconut_match_set_name_lot  #120 (line in Coconut source)
            if _coconut_case_match_check_0 and not (offer.amount <= lot.amount):  #120 (line in Coconut source)
                _coconut_case_match_check_0 = False  #120 (line in Coconut source)
                if not TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #120 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                assert offer.amount <= lot.amount  #120 (line in Coconut source)
            return _coconut_tail_call_of(refused)(  #121 (line in Coconut source)
                GrpcFailedPrecondition(), f"{lot.bidder} bids {lot.amount} already")  #122 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                lot = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #124 (line in Coconut source)
                _coconut_match_set_name_lot = _coconut.unmatched  #124 (line in Coconut source)
                lot = _coconut.unmatched  #124 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #124 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #124 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #124 (line in Coconut source)
                    _coconut_match_set_name_lot = _coconut_match_temp_2[0]  #124 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_0:  #124 (line in Coconut source)
                lot = _coconut_match_set_name_lot  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return _coconut_tail_call_of(Right)(lot._replace(bidder=offer.bidder, amount=offer.amount))  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            lot = _coconut_sentinel  #126 (line in Coconut source)
            assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #126 (line in Coconut source)
        return found  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bid)  #115 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def changed(lots: TVar[Lots], change: _coconut.typing.Callable[[Lots], Either[GrpcException, Lot]]) -> IO[Lot]:  #130 (line in Coconut source)
    """Changes one of the lots, unless there's something wrong with that."""  #131 (line in Coconut source)

    @do  #133 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "Either": lambda: not TYPE_CHECKING and Either, "GrpcException": lambda: not TYPE_CHECKING and GrpcException, "Lot": lambda: not TYPE_CHECKING and Lot})  #134 (line in Coconut source)
    async def transaction() -> STM[Either[GrpcException, Lot]]:  #134 (line in Coconut source)
        before = await readTVar(lots)  #135 (line in Coconut source)
        result = change(before)  #136 (line in Coconut source)
        await writeTVar(  #137 (line in Coconut source)
            lots, either(lambda _: before, lambda lot: {**before, lot.thing: lot}, result))  #138 (line in Coconut source)
        return pure(result)  #140 (line in Coconut source)


    return _coconut_tail_call_of(atomically(transaction()).__bind__)(_coconut_partial(either, throwIO, pure))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed)  #130 (line in Coconut source)


@do  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
async def selling(lots: TVar[Lots], sale: Sale) -> IO[Lot]:  #146 (line in Coconut source)
    lot = await changed(lots, _coconut_complex_partial(with_sale, {1: sale}, 2, ()))  #147 (line in Coconut source)
    await forkIO(threadDelay(round(sale.seconds * 1000000)).__bind__(lambda _: atomically(  #148 (line in Coconut source)
        modifyTVar(lots, lambda before: {  #149 (line in Coconut source)
            **before, sale.thing: before[sale.thing]._replace(isSold=True)}))))  #150 (line in Coconut source)
    return pure(lot)  #153 (line in Coconut source)



@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def watching(  #157 (line in Coconut source)
    lots: TVar[Lots],  #158 (line in Coconut source)
    thing: str,  #159 (line in Coconut source)
    send: _coconut.typing.Callable[[AnyNextElem[Lot]], IO[T.Any]],  #160 (line in Coconut source)
    last: Maybe[Either[GrpcException, Lot]]=nothing  #161 (line in Coconut source)
    ) -> IO[T.Any]:  #162 (line in Coconut source)
    """Sends how a lot is now, and again whenever that changes, until it's sold."""  #163 (line in Coconut source)

    @do  #165 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STM": lambda: not TYPE_CHECKING and STM, "Either": lambda: not TYPE_CHECKING and Either, "GrpcException": lambda: not TYPE_CHECKING and GrpcException, "Lot": lambda: not TYPE_CHECKING and Lot})  #166 (line in Coconut source)
    async def news() -> STM[Either[GrpcException, Lot]]:  #166 (line in Coconut source)
        found = find(await readTVar(lots), thing)  #167 (line in Coconut source)
        await check(Just(found) != last)  #168 (line in Coconut source)
        return pure(found)  #169 (line in Coconut source)


    lot = await atomically(news()).__bind__(_coconut_partial(either, throwIO, pure))  #171 (line in Coconut source)
    await send(NextElem(lot))  #172 (line in Coconut source)
    return send(NoNextElem()) if lot.isSold else watching(  #173 (line in Coconut source)
        lots, thing, send, Just(Right(lot)))  #174 (line in Coconut source)



@do  #178 (line in Coconut source)
@_coconut_lazy_annotated  #179 (line in Coconut source)
async def auction() -> IO[Server]:  #179 (line in Coconut source)
    lots: TVar[Lots] = await newTVarIO({})  #180 (line in Coconut source)
    return pure(GRPC.mkGrpcServer(GRPC.defaultServerParams, [  #181 (line in Coconut source)
        GRPC.mkNonStreaming(sell, _coconut_partial(selling, lots)),  #182 (line in Coconut source)
        GRPC.mkNonStreaming(bid, lambda offer: changed(lots, _coconut_complex_partial(with_bid, {1: offer}, 2, ()))),  #183 (line in Coconut source)
        GRPC.mkServerStreaming(watch, lambda which, send: watching(lots, which.name, send))]))  #184 (line in Coconut source)



@_coconut_tco  #188 (line in Coconut source)
def on_port(port: int) -> GRPC.ServerConfig:  #188 (line in Coconut source)
    return _coconut_tail_call_of(GRPC.ServerConfig)(  #188 (line in Coconut source)
        Just(GRPC.InsecureConfig(Just("127.0.0.1"), port)))  #189 (line in Coconut source)


# The client:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on_port)  #188 (line in Coconut source)


def described(lot: Lot) -> str:  #196 (line in Coconut source)
    return (f"{lot.thing}: {lot.amount} from {lot.bidder}" if lot.bidder  #197 (line in Coconut source)
        else f"{lot.thing}: no bids"  #198 (line in Coconut source)
        ) + (", sold" if lot.isSold else "")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(described)  #196 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def say(lot: Lot) -> IO[Unit]:  #202 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(described(lot))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(say)  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def ask(action: _coconut.typing.Callable[[Connection], IO[T.Any]], port: int) -> IO[T.Any]:  #205 (line in Coconut source)
    return _coconut_tail_call_of(withConnection)(defaultConnParams, ServerInsecure(Address("127.0.0.1", port)), action)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def show_lot(conn: Connection, thing: str) -> IO[T.Any]:  #209 (line in Coconut source)
    return _coconut_tail_call_of(serverStreaming)(conn, watch, Thing(thing), lambda receive: whileNext_(receive, say))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_lot)  #209 (line in Coconut source)


_PORT = 50051  #213 (line in Coconut source)


@do  #216 (line in Coconut source)
@_coconut_lazy_annotated  #217 (line in Coconut source)
async def client(action: _coconut.typing.Callable[[Connection], IO[T.Any]]) -> IO[T.Any]:  #217 (line in Coconut source)
    result = await try_(ask(action, _PORT), GrpcException)  #218 (line in Coconut source)
    return either(  #219 (line in Coconut source)
        lambda err: putStrLn(fromMaybe("the server is gone", err.grpcErrorMessage)),  #220 (line in Coconut source)
        pure,  #221 (line in Coconut source)
        result)  #222 (line in Coconut source)



if __name__ == "__main__":  #226 (line in Coconut source)
    _coconut_case_match_to_1 = sys.argv[1:]  #227 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #228 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #228 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #228 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == "proto"):  #228 (line in Coconut source)
            _coconut_case_match_check_1 = True  #228 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #228 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["proto"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #228 (line in Coconut source)
        print(proto_file(), end="")  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #230 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #230 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1) and (_coconut_case_match_to_1[0] == "serve"):  #230 (line in Coconut source)
                _coconut_case_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #230 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["serve"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            unIO(auction().__bind__(  #231 (line in Coconut source)
                _coconut_partial(GRPC.runServer, defaultHTTP2Settings, on_port(_PORT))))  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #234 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #234 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #234 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut.unmatched  #234 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut.unmatched  #234 (line in Coconut source)
                thing = _coconut.unmatched  #234 (line in Coconut source)
                seconds = _coconut.unmatched  #234 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] == "sell"):  #234 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut_case_match_to_1[1]  #234 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_case_match_to_1[2]  #234 (line in Coconut source)
                _coconut_case_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_case_match_check_1:  #234 (line in Coconut source)
                thing = _coconut_match_set_name_thing  #234 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #234 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #234 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["sell", thing, seconds]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
            unIO(client(  #235 (line in Coconut source)
                lambda conn: nonStreaming(conn, sell, Sale(thing, float(seconds))).__bind__(  #236 (line in Coconut source)
                    say)))  #237 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 4:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #240 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #240 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut.unmatched  #240 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut.unmatched  #240 (line in Coconut source)
                _coconut_match_set_name_bidder = _coconut.unmatched  #240 (line in Coconut source)
                thing = _coconut.unmatched  #240 (line in Coconut source)
                amount = _coconut.unmatched  #240 (line in Coconut source)
                bidder = _coconut.unmatched  #240 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 4) and (_coconut_case_match_to_1[0] == "bid"):  #240 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut_case_match_to_1[1]  #240 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut_case_match_to_1[2]  #240 (line in Coconut source)
                _coconut_match_set_name_bidder = _coconut_case_match_to_1[3]  #240 (line in Coconut source)
                _coconut_case_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_case_match_check_1:  #240 (line in Coconut source)
                thing = _coconut_match_set_name_thing  #240 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #240 (line in Coconut source)
                bidder = _coconut_match_set_name_bidder  #240 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #240 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["bid", thing, amount, bidder]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #240 (line in Coconut source)
            unIO(client(  #241 (line in Coconut source)
                lambda conn: nonStreaming(  #242 (line in Coconut source)
                    conn, bid, Offer(thing, bidder, int(amount))  #243 (line in Coconut source)
                ).__bind__(say)))  #244 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #246 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #246 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut.unmatched  #246 (line in Coconut source)
                thing = _coconut.unmatched  #246 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == "watch"):  #246 (line in Coconut source)
                _coconut_match_set_name_thing = _coconut_case_match_to_1[1]  #246 (line in Coconut source)
                _coconut_case_match_check_1 = True  #246 (line in Coconut source)
            if _coconut_case_match_check_1:  #246 (line in Coconut source)
                thing = _coconut_match_set_name_thing  #246 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #246 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["watch", thing]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #246 (line in Coconut source)
            unIO(client(_coconut_complex_partial(show_lot, {1: thing}, 2, ())))  #247 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
        sys.exit(  #249 (line in Coconut source)
            "usage: auction proto|serve|sell THING SECONDS|bid THING N NAME|watch THING")  #250 (line in Coconut source)
