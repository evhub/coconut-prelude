#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad6e68fc

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Subscriptions/ClientConnectionStore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Subscriptions.ClientConnectionStore: who's connected, and what
they've subscribed to. It's immutable, and Updates are functions of it.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Data.Map import alter  #11 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLResponse  #12 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlData  #13 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import toApolloResponse  #13 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Event import Event  #14 (line in Coconut source)
from prelude.Data.UUID import UUID  #15 (line in Coconut source)


class SessionID(_coconut.NamedTuple("SessionID", [("cid", 'UUID'), ("sid", 'str')])):  #18 (line in Coconut source)
    """
    data SessionID = SessionID {cid :: UUID, sid :: Text}
    """  #21 (line in Coconut source)


    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('cid', 'sid')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        cid: UUID  #18 (line in Coconut source)
        sid: str  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cid, sid,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cid', 'sid'))  #18 (line in Coconut source)

class ClientConnection(_coconut.NamedTuple("ClientConnection", [("connectionId", 'UUID'), ("connectionCallback", '_coconut.typing.Callable[[bytes], T.Any]'), ("connectionSessionIds", '_coconut.typing.Sequence[str]')])):  #24 (line in Coconut source)
    """
    data ClientConnection m = ClientConnection
      { connectionId :: UUID, connectionCallback :: ByteString -> m ()
      , connectionSessionIds :: [Text] }
    -- with an id for each thing that it's subscribed to
    """  #34 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('connectionId', 'connectionCallback', 'connectionSessionIds')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        connectionId: UUID  #24 (line in Coconut source)
        connectionCallback: _coconut.typing.Callable[[bytes], T.Any]  #24 (line in Coconut source)
        connectionSessionIds: _coconut.typing.Sequence[str]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectionId, connectionCallback, connectionSessionIds,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    def __new__(cls,  #24 (line in Coconut source)
        connectionId: UUID,  #25 (line in Coconut source)
        connectionCallback: _coconut.typing.Callable[[bytes], T.Any],  #26 (line in Coconut source)
        connectionSessionIds: _coconut.typing.Sequence[str]=()):  #27 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectionId, connectionCallback, connectionSessionIds))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #24 (line in Coconut source)
        _field_defaults = {"connectionSessionIds": __new__.__defaults__[0]}  #24 (line in Coconut source)

    def __show__(self) -> str:  #36 (line in Coconut source)
        return f"ClientConnection {{ id = {self.connectionId}, sessions = {self.connectionSessionIds} }}"  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectionId', 'connectionCallback', 'connectionSessionIds'))  #37 (line in Coconut source)

class ClientSession(_coconut.NamedTuple("ClientSession", [("sessionChannel", 'T.Any'), ("sessionCallback", '_coconut.typing.Callable[[Event], T.Any]')])):  #40 (line in Coconut source)
    """
    data ClientSession e m = ClientSession
      {sessionChannel :: Channel e, sessionCallback :: e -> m ByteString}
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('sessionChannel', 'sessionCallback')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        sessionChannel: T.Any  #40 (line in Coconut source)
        sessionCallback: _coconut.typing.Callable[[Event], T.Any]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sessionChannel, sessionCallback,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    def __show__(self) -> str:  #45 (line in Coconut source)
        return "ClientSession"  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sessionChannel', 'sessionCallback'))  #45 (line in Coconut source)

class ClientConnectionStore(_coconut.NamedTuple("ClientConnectionStore", [("clientConnections", 'T.Mapping[UUID, ClientConnection]'), ("clientSessions", 'T.Mapping[SessionID, ClientSession]'), ("activeChannels", 'T.Mapping[T.Any, _coconut.typing.Sequence[SessionID]]')])):  #48 (line in Coconut source)
    """
    data ClientConnectionStore e m = ClientConnectionStore
      { clientConnections :: HashMap UUID (ClientConnection m)
      , clientSessions :: HashMap SessionID (ClientSession e m)
      , activeChannels :: HashMap channel [SessionID] }
    """  #58 (line in Coconut source)


    #: empty :: ClientConnectionStore e m
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('clientConnections', 'clientSessions', 'activeChannels')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        clientConnections: T.Mapping[UUID, ClientConnection]  #48 (line in Coconut source)
        clientSessions: T.Mapping[SessionID, ClientSession]  #48 (line in Coconut source)
        activeChannels: T.Mapping[T.Any, _coconut.typing.Sequence[SessionID]]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clientConnections, clientSessions, activeChannels,) = _coconut.data_field_getters(3)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        clientConnections: T.Mapping[UUID, ClientConnection]=frozendict(),  #49 (line in Coconut source)
        clientSessions: T.Mapping[SessionID, ClientSession]=frozendict(),  #50 (line in Coconut source)
        activeChannels: T.Mapping[T.Any, _coconut.typing.Sequence[SessionID]]=frozendict()):  #51 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (clientConnections, clientSessions, activeChannels))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #48 (line in Coconut source)
        _field_defaults = {"clientConnections": __new__.__defaults__[0], "clientSessions": __new__.__defaults__[1], "activeChannels": __new__.__defaults__[2]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clientConnections', 'clientSessions', 'activeChannels'))  #48 (line in Coconut source)

empty: ClientConnectionStore = ClientConnectionStore()  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    Updates = _coconut.TypeAliasType("Updates", '_coconut.typing.Callable[[ClientConnectionStore], ClientConnectionStore]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Updates = _coconut_type_alias('Updates', '_coconut.typing.Callable[[ClientConnectionStore], ClientConnectionStore]', _coconut.globals())  #65 (line in Coconut source)



def toList(store: ClientConnectionStore) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[UUID, ClientConnection])]:  #68 (line in Coconut source)
    """
    toList :: ClientConnectionStore e m -> [(UUID, ClientConnection m)]
    """  #71 (line in Coconut source)
    return list(store.clientConnections.items())  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #68 (line in Coconut source)


def storedSessions(store: ClientConnectionStore) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[SessionID, ClientSession])]:  #75 (line in Coconut source)
    """
    storedSessions :: ClientConnectionStore e m -> [(SessionID, ClientSession e m)]
    """  #78 (line in Coconut source)
    return list(store.clientSessions.items())  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storedSessions)  #75 (line in Coconut source)


def storedChannels(store: ClientConnectionStore) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[SessionID]])]:  #82 (line in Coconut source)
    """
    storedChannels :: ClientConnectionStore e m -> [(channel, [SessionID])]
    """  #85 (line in Coconut source)
    return list(store.activeChannels.items())  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storedChannels)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def publish(event: Event, store: ClientConnectionStore) -> T.Any:  #89 (line in Coconut source)
    """
    publish :: Monad m => Event channel content -> ClientConnectionStore e m -> m ()
    -- tells everybody who has subscribed to one of its channels
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(_send, event, store), [  #94 (line in Coconut source)
        session  #95 (line in Coconut source)
        for channel in event.channels  #96 (line in Coconut source)
        for session in store.activeChannels.get(channel, [])  #97 (line in Coconut source)
        if session in store.clientSessions and session.cid in store.clientConnections])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publish)  #89 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _send(event: Event, store: ClientConnectionStore, session: SessionID) -> T.Any:  #102 (line in Coconut source)
    return _coconut_tail_call_of(bind)(  #103 (line in Coconut source)
        T.cast(T.Any, store.clientSessions[session].sessionCallback(event)),  #104 (line in Coconut source)
        store.clientConnections[session.cid].connectionCallback)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _with_sessions(  #109 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], _coconut.typing.Sequence[str]],  #110 (line in Coconut source)
    cid: UUID,  #111 (line in Coconut source)
    connections: T.Mapping[UUID, ClientConnection]  #112 (line in Coconut source)
    ) -> T.Mapping[UUID, ClientConnection]:  #113 (line in Coconut source)
    return _coconut_tail_call_of(alter)(_coconut_lambda_partial(  #114 (line in Coconut source)
        fmap, lambda x: x._replace(connectionSessionIds=func(x.connectionSessionIds))),  #115 (line in Coconut source)
        cid,  #116 (line in Coconut source)
        connections)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_sessions)  #109 (line in Coconut source)


def startSession(  #121 (line in Coconut source)
    channel: T.Any,  #122 (line in Coconut source)
    resolver: _coconut.typing.Callable[[Event], T.Any],  #123 (line in Coconut source)
    session: SessionID,  #124 (line in Coconut source)
    store: ClientConnectionStore  #125 (line in Coconut source)
    ) -> ClientConnectionStore:  #126 (line in Coconut source)
    """
    startSession :: Channel e -> (e -> m GQLResponse) -> SessionID -> Updates e m
    """  #129 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _coconut_where_answer_0(event: Event) -> T.Any:  #130 (line in Coconut source)
        @_coconut_tco  #138 (line in Coconut source)
        def _coconut_lambda_0(x: GQLResponse):  #140 (line in Coconut source)
            return _coconut_tail_call_of(toApolloResponse)(GqlData(), Just(session.sid), Just(x))  #141 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #138 (line in Coconut source)
                lambda: {"GQLResponse": lambda: GQLResponse})  #140 (line in Coconut source)



        return _coconut_tail_call_of(fmap)((_coconut_lambda_0),  #138 (line in Coconut source)
            resolver(event))  #144 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_answer_0, None, lambda: {"Event": lambda: Event, "T": lambda: T})  #138 (line in Coconut source)


    return ClientConnectionStore(  #130 (line in Coconut source)
        _with_sessions(lambda ids: [*ids, session.sid], session.cid, store.clientConnections),  #131 (line in Coconut source)
        frozendict({**store.clientSessions, session: ClientSession(channel, _coconut_where_answer_0)}),  #132 (line in Coconut source)
        frozendict({  #133 (line in Coconut source)
            **store.activeChannels,  #134 (line in Coconut source)
            channel: [*store.activeChannels.get(channel, []), session]}))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(startSession)  #121 (line in Coconut source)


def endSession(  #148 (line in Coconut source)
    session: SessionID,  #149 (line in Coconut source)
    store: ClientConnectionStore  #150 (line in Coconut source)
    ) -> ClientConnectionStore:  #151 (line in Coconut source)
    """
    endSession :: SessionID -> Updates e m
    """  #154 (line in Coconut source)
    return ClientConnectionStore(  #155 (line in Coconut source)
        _with_sessions(  #156 (line in Coconut source)
            lambda ids: [i for i in ids if i != session.sid],  #157 (line in Coconut source)
            session.cid,  #158 (line in Coconut source)
            store.clientConnections),  #159 (line in Coconut source)
        _without([session,], store.clientSessions),  #161 (line in Coconut source)
        _without_sessions([session,], store.activeChannels))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endSession)  #148 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def _without(keys: _coconut.typing.Iterable[_coconut_typevar_K_0], xs: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in xs.items() if k not in keys})  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #166 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _without_sessions(  #170 (line in Coconut source)
    gone: T.Container[SessionID],  #171 (line in Coconut source)
    channels: T.Mapping[T.Any, _coconut.typing.Sequence[SessionID]]  #172 (line in Coconut source)
    ) -> T.Mapping[T.Any, _coconut.typing.Sequence[SessionID]]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #174 (line in Coconut source)
        channel: left  #175 (line in Coconut source)
        for channel, sessions in channels.items()  #176 (line in Coconut source)
        for left in [[s for s in sessions if s not in gone],]  #177 (line in Coconut source)
        if left})  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_sessions)  #170 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def insertConnection(  #182 (line in Coconut source)
    cid: UUID,  #183 (line in Coconut source)
    callback: _coconut.typing.Callable[[bytes], T.Any],  #184 (line in Coconut source)
    store: ClientConnectionStore  #185 (line in Coconut source)
    ) -> ClientConnectionStore:  #186 (line in Coconut source)
    """
    insertConnection :: UUID -> (ByteString -> m ()) -> Updates e m
    -- which changes nothing if it's there already
    """  #190 (line in Coconut source)
    if cid in store.clientConnections:  #192 (line in Coconut source)
        return store  #192 (line in Coconut source)
    return _coconut_tail_call_of(store._replace)(clientConnections=frozendict({  #193 (line in Coconut source)
            **store.clientConnections, cid: ClientConnection(cid, callback)}))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertConnection)  #182 (line in Coconut source)


def delete(cid: UUID, store: ClientConnectionStore) -> ClientConnectionStore:  #199 (line in Coconut source)
    """
    delete :: UUID -> Updates e m
    -- with everything that it had subscribed to
    """  #203 (line in Coconut source)
    _coconut_where_sessions_0 = [s for s in store.clientSessions if s.cid == cid]  #209 (line in Coconut source)


    return ClientConnectionStore(  #204 (line in Coconut source)
        _without([cid,], store.clientConnections),  #205 (line in Coconut source)
        _without(_coconut_where_sessions_0, store.clientSessions),  #206 (line in Coconut source)
        _without_sessions(_coconut_where_sessions_0, store.activeChannels))  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #199 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "ClientConnection",  #213 (line in Coconut source)
    "ClientConnectionStore",  #214 (line in Coconut source)
    "ClientSession",  #215 (line in Coconut source)
    "delete",  #216 (line in Coconut source)
    "empty",  #217 (line in Coconut source)
    "endSession",  #218 (line in Coconut source)
    "insertConnection",  #219 (line in Coconut source)
    "publish",  #220 (line in Coconut source)
    "SessionID",  #221 (line in Coconut source)
    "startSession",  #222 (line in Coconut source)
    "storedChannels",  #223 (line in Coconut source)
    "storedSessions",  #224 (line in Coconut source)
    "toList",  #225 (line in Coconut source)
    "Updates"]  #226 (line in Coconut source)
