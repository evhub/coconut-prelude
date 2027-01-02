#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49e4c9ba

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Hasql/Pool/Config.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Pool.Config: how a pool should be, as a list of settings, of which
later ones win:

    settings([size(10), staticConnectionSettings(hostAndPort("db", 5432) <> user("app"))])

Times are DiffTimes, or numbers of seconds, as in Haskell a DiffTime can be
written.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #16 (line in Coconut source)
from prelude.Hasql.Connection.Settings import Settings  #17 (line in Coconut source)
from prelude.Hasql.Connection.Settings import connectionString  #17 (line in Coconut source)
from prelude.Hasql.Pool.Observation import Observation  #18 (line in Coconut source)
from prelude.Hasql.Session import Session  #19 (line in Coconut source)


class _coconut_union_ReuseOrder(_coconut.union_base):  #22 (line in Coconut source)
    """
    data ReuseOrder = LIFO | FIFO
    -- which of the connections that aren't used is next: the last one that
    --  was, so that there are only as many as are needed, or the first
    """  #27 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LIFO], _coconut.typing.Type[FIFO]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReuseOrder]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('LIFO', 'FIFO')  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ReuseOrder = _coconut.class_named(_coconut_py_str('ReuseOrder'))(_coconut_union_ReuseOrder)  #22 (line in Coconut source)
class LIFO(_coconut_union_ReuseOrder, _coconut.collections.namedtuple("LIFO", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class FIFO(_coconut_union_ReuseOrder, _coconut.collections.namedtuple("FIFO", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    ReuseOrder: _coconut.typing.TypeAlias = LIFO | FIFO  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_ReuseOrder.__union_variants__ = (LIFO, FIFO)  #22 (line in Coconut source)
    _coconut_union_ReuseOrder.__union__ = _coconut_union_ReuseOrder  #22 (line in Coconut source)
    ReuseOrder = _coconut_union_ReuseOrder  #22 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def _nothing_observed(_: Observation) -> IO[Unit]:  #32 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_observed)  #32 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("size", 'int'), ("acquisitionTimeout", 'float'), ("agingTimeout", 'float'), ("idlenessTimeout", 'float'), ("connectionSettingsProvider", 'IO[Settings]'), ("observationHandler", '_coconut.typing.Callable[[Observation], IO[T.Any]]'), ("initSession", 'Session[T.Any]'), ("reuseOrder", 'ReuseOrder')])):  #35 (line in Coconut source)
    """
    data Config
    """  #49 (line in Coconut source)


    #: a change of a Config
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('size', 'acquisitionTimeout', 'agingTimeout', 'idlenessTimeout', 'connectionSettingsProvider', 'observationHandler', 'initSession', 'reuseOrder')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        size: int  #35 (line in Coconut source)
        acquisitionTimeout: float  #35 (line in Coconut source)
        agingTimeout: float  #35 (line in Coconut source)
        idlenessTimeout: float  #35 (line in Coconut source)
        connectionSettingsProvider: IO[Settings]  #35 (line in Coconut source)
        observationHandler: _coconut.typing.Callable[[Observation], IO[T.Any]]  #35 (line in Coconut source)
        initSession: Session[T.Any]  #35 (line in Coconut source)
        reuseOrder: ReuseOrder  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, acquisitionTimeout, agingTimeout, idlenessTimeout, connectionSettingsProvider, observationHandler, initSession, reuseOrder,) = _coconut.data_field_getters(8)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    def __new__(cls,  #35 (line in Coconut source)
        size: int=3,  #36 (line in Coconut source)
        acquisitionTimeout: float=10,  #37 (line in Coconut source)
        agingTimeout: float=60 * 60 * 24,  #38 (line in Coconut source)
        idlenessTimeout: float=60 * 10,  #39 (line in Coconut source)
        connectionSettingsProvider: IO[Settings]=pure(  #40 (line in Coconut source)
            connectionString("postgresql://postgres:postgres@localhost:5432/postgres")),  #41 (line in Coconut source)
        observationHandler: _coconut.typing.Callable[[Observation], IO[T.Any]]=_nothing_observed,  #43 (line in Coconut source)
        initSession: Session[T.Any]=Session.__pure__(()),  #44 (line in Coconut source)
        reuseOrder: ReuseOrder=FIFO()):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size, acquisitionTimeout, agingTimeout, idlenessTimeout, connectionSettingsProvider, observationHandler, initSession, reuseOrder))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #35 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0], "acquisitionTimeout": __new__.__defaults__[1], "agingTimeout": __new__.__defaults__[2], "idlenessTimeout": __new__.__defaults__[3], "connectionSettingsProvider": __new__.__defaults__[4], "observationHandler": __new__.__defaults__[5], "initSession": __new__.__defaults__[6], "reuseOrder": __new__.__defaults__[7]}  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'acquisitionTimeout', 'agingTimeout', 'idlenessTimeout', 'connectionSettingsProvider', 'observationHandler', 'initSession', 'reuseOrder'))  #35 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    Setting = _coconut.TypeAliasType("Setting", '_coconut.typing.Callable[[Config], Config]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    Setting = _coconut_type_alias('Setting', '_coconut.typing.Callable[[Config], Config]', _coconut.globals())  #53 (line in Coconut source)



def settings(changes: _coconut.typing.Sequence[Setting]) -> Config:  #56 (line in Coconut source)
    """
    settings :: [Setting] -> Config
    """  #59 (line in Coconut source)
    return reduce(lambda config, change: change(config), changes, Config())  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(settings)  #56 (line in Coconut source)


def _seconds(time: _coconut.typing.Union[DiffTime, float]) -> float:  #63 (line in Coconut source)
    return time.picoseconds / 10**12 if (isinstance)(time, DiffTime) else T.cast(float, time)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #63 (line in Coconut source)


def size(number: int) -> Setting:  #67 (line in Coconut source)
    """
    size :: Int -> Setting
    -- how many connections there can be: 3, unless there's this
    """  #71 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", size=number)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #67 (line in Coconut source)


def acquisitionTimeout(time: _coconut.typing.Union[DiffTime, float]) -> Setting:  #75 (line in Coconut source)
    """
    acquisitionTimeout :: DiffTime -> Setting
    -- how long to wait for a connection when all are used: 10 seconds
    """  #79 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", acquisitionTimeout=_seconds(time))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquisitionTimeout)  #75 (line in Coconut source)


def agingTimeout(time: _coconut.typing.Union[DiffTime, float]) -> Setting:  #83 (line in Coconut source)
    """
    agingTimeout :: DiffTime -> Setting
    -- how old a connection can get, and still be used for another session: a day
    """  #87 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", agingTimeout=_seconds(time))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(agingTimeout)  #83 (line in Coconut source)


def idlenessTimeout(time: _coconut.typing.Union[DiffTime, float]) -> Setting:  #91 (line in Coconut source)
    """
    idlenessTimeout :: DiffTime -> Setting
    -- how long a connection is kept that isn't used: 10 minutes
    """  #95 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", idlenessTimeout=_seconds(time))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idlenessTimeout)  #91 (line in Coconut source)


def staticConnectionSettings(connection: Settings) -> Setting:  #99 (line in Coconut source)
    """
    staticConnectionSettings :: Connection.Settings -> Setting
    """  #102 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", connectionSettingsProvider=pure(connection))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticConnectionSettings)  #99 (line in Coconut source)


def dynamicConnectionSettings(provider: IO[Settings]) -> Setting:  #106 (line in Coconut source)
    """
    dynamicConnectionSettings :: IO Connection.Settings -> Setting
    -- what finds out how to connect, each time, as with passwords that change
    """  #110 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", connectionSettingsProvider=provider)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dynamicConnectionSettings)  #106 (line in Coconut source)


def observationHandler(handler: _coconut.typing.Callable[[Observation], IO[T.Any]]) -> Setting:  #114 (line in Coconut source)
    """
    observationHandler :: (Observation -> IO ()) -> Setting
    -- what to do with a pool's observations, which shouldn't take long. Its
    --  exceptions are ignored
    """  #119 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", observationHandler=handler)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observationHandler)  #114 (line in Coconut source)


def initSession(session: Session[T.Any]) -> Setting:  #123 (line in Coconut source)
    """
    initSession :: Session () -> Setting
    -- what every new connection starts with, such as setting its search_path
    """  #127 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", initSession=session)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initSession)  #123 (line in Coconut source)


def reuseOrder(order: ReuseOrder) -> Setting:  #131 (line in Coconut source)
    """
    reuseOrder :: ReuseOrder -> Setting
    """  #134 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", reuseOrder=order)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reuseOrder)  #131 (line in Coconut source)


__all__ = [  #138 (line in Coconut source)
    "acquisitionTimeout",  #139 (line in Coconut source)
    "agingTimeout",  #140 (line in Coconut source)
    "Config",  #141 (line in Coconut source)
    "dynamicConnectionSettings",  #142 (line in Coconut source)
    "FIFO",  #143 (line in Coconut source)
    "idlenessTimeout",  #144 (line in Coconut source)
    "initSession",  #145 (line in Coconut source)
    "LIFO",  #146 (line in Coconut source)
    "observationHandler",  #147 (line in Coconut source)
    "ReuseOrder",  #148 (line in Coconut source)
    "reuseOrder",  #149 (line in Coconut source)
    "Setting",  #150 (line in Coconut source)
    "settings",  #151 (line in Coconut source)
    "size",  #152 (line in Coconut source)
    "staticConnectionSettings"]  #153 (line in Coconut source)
