#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x66728d7a

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../../prelude-source/Hakyll/Core/Routes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Routes (the hakyll package): where an item is written to in the
site.

    route(setExtension("html"))
    route(gsubRoute("posts/", _ => "articles/") `composeRoutes` setExtension("html"))

One without a route isn't written, but can be loaded by others. The first of
the Routes that are put together with <> that has somewhere for an item is
where it goes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import fromFilePath  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import AnyPattern  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import asPattern  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import matcher  #25 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #26 (line in Coconut source)
from prelude.Hakyll.Core.Provider import Provider  #27 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceMetadata  #27 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import removeWinPathSeparator  #28 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import replaceAll  #28 (line in Coconut source)
from prelude.System.FilePath import normalise  #29 (line in Coconut source)
from prelude.System.FilePath import replaceExtension  #29 (line in Coconut source)

#: type UsedMetadata = Bool
if TYPE_CHECKING:  #32 (line in Coconut source)
    UsedMetadata = _coconut.TypeAliasType("UsedMetadata", 'bool')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    UsedMetadata = _coconut_type_alias('UsedMetadata', 'bool', _coconut.globals())  #32 (line in Coconut source)



class RoutesRead(_coconut.NamedTuple("RoutesRead", [("routesProvider", 'Provider'), ("routesUnderlying", 'Identifier')])):  #35 (line in Coconut source)
    """
    data RoutesRead = RoutesRead {routesProvider :: Provider, routesUnderlying :: Identifier}
    """  #38 (line in Coconut source)


    #: Where something goes, if anywhere, and whether its metadata decided that
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('routesProvider', 'routesUnderlying')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        routesProvider: Provider  #35 (line in Coconut source)
        routesUnderlying: Identifier  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routesProvider, routesUnderlying,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routesProvider', 'routesUnderlying'))  #35 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    _Route = _coconut.TypeAliasType("_Route", '_coconut.typing.Callable[[RoutesRead, Identifier], IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _Route = _coconut_type_alias('_Route', '_coconut.typing.Callable[[RoutesRead, Identifier], IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]]', _coconut.globals())  #42 (line in Coconut source)



class Routes(_coconut.NamedTuple("Routes", [("alternatives", 'T.Tuple[(_coconut.typing.Tuple[_coconut.typing.Callable[[Identifier], bool], _Route]), ...]')])):  #45 (line in Coconut source)
    """
    data Routes
    -- each with a check of what it's for, so that most needn't be tried
    """  #49 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('alternatives',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        alternatives: T.Tuple[(_coconut.typing.Tuple[_coconut.typing.Callable[[Identifier], bool], _Route]), ...]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alternatives,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __mappend__(self, other: Routes) -> Routes:  #51 (line in Coconut source)
        return Routes(  #51 (line in Coconut source)
            (*self.alternatives, *other.alternatives))  #52 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __mempty__() -> Routes:  #56 (line in Coconut source)
        return Routes(())  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<Routes>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alternatives',))  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _first(  #61 (line in Coconut source)
    routes: T.Tuple[(_coconut.typing.Tuple[_coconut.typing.Callable[[Identifier], bool], _Route]), ...],  #62 (line in Coconut source)
    read: RoutesRead,  #63 (line in Coconut source)
    name: Identifier,  #64 (line in Coconut source)
    start: int=0  #65 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]:  #66 (line in Coconut source)
    _coconut_where_at_0 = next(  #73 (line in Coconut source)
        (i for i in range(start, len(routes)) if routes[i][0](name)), len(routes))  #74 (line in Coconut source)


    if _coconut_where_at_0 < len(routes):  #72 (line in Coconut source)
        return _coconut_tail_call_of(routes[_coconut_where_at_0][1](read, name).__bind__)(  #67 (line in Coconut source)
            lambda found: (  #68 (line in Coconut source)
                IO.__pure__(found) if (isinstance)(found[0], Just)  #69 (line in Coconut source)
                else _first(routes, read, name, _coconut_where_at_0 + 1)))  #70 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((Nothing(), False))  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #61 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def runRoutes(  #78 (line in Coconut source)
    routes: Routes,  #79 (line in Coconut source)
    provider: Provider,  #80 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str]  #81 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]:  #82 (line in Coconut source)
    """
    runRoutes :: Routes -> Provider -> Identifier -> IO (Maybe FilePath, UsedMetadata)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_first)(  #86 (line in Coconut source)
        routes.alternatives, RoutesRead(provider, asIdentifier(name)), asIdentifier(name))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRoutes)  #78 (line in Coconut source)


def customRoute(func: _coconut.typing.Callable[[Identifier], str]) -> Routes:  #91 (line in Coconut source)
    """
    customRoute :: (Identifier -> FilePath) -> Routes
    """  #94 (line in Coconut source)
    return Routes((  #95 (line in Coconut source)
        (const(True), lambda _, name: IO.__pure__((Just(func(name)), False))),))  #96 (line in Coconut source)


#: idRoute :: Routes
#: -- to a file with the item's name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(customRoute)  #91 (line in Coconut source)


idRoute: Routes = customRoute(toFilePath)  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def constRoute(path: str) -> Routes:  #105 (line in Coconut source)
    """
    constRoute :: FilePath -> Routes
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(customRoute)(lambda _: path)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constRoute)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def setExtension(extension: str) -> Routes:  #112 (line in Coconut source)
    """
    setExtension :: String -> Routes
    -- to a file with the item's name, and an extension in place of its own
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(customRoute)(lambda name: replaceExtension(toFilePath(name), extension))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setExtension)  #112 (line in Coconut source)


def _both(x: _coconut.typing.Callable[[Identifier], bool], y: _coconut.typing.Callable[[Identifier], bool]) -> (_coconut.typing.Callable[[Identifier], bool]):  #120 (line in Coconut source)
    return lambda name: x(name) and y(name)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #120 (line in Coconut source)


def matchRoute(pattern: AnyPattern, routes: Routes) -> Routes:  #124 (line in Coconut source)
    """
    matchRoute :: Pattern -> Routes -> Routes
    -- only for the items that match a pattern
    """  #128 (line in Coconut source)
    _coconut_where_wanted_0 = matcher(asPattern(pattern))  #132 (line in Coconut source)


    return Routes(tuple(  #129 (line in Coconut source)
        ((_both(_coconut_where_wanted_0, also), route) for also, route in routes.alternatives)))  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRoute)  #124 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def gsubRoute(pattern: str, func: _coconut.typing.Callable[[str], str]) -> Routes:  #135 (line in Coconut source)
    """
    gsubRoute :: String -> (String -> String) -> Routes
    -- to a file with the item's name, where what matches a regular
    --  expression is replaced
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(customRoute)(  #141 (line in Coconut source)
        lambda name:  #142 (line in Coconut source)
        (normalise)(  #145 (line in Coconut source)
        (replaceAll)(pattern, func,  #144 (line in Coconut source)
        (removeWinPathSeparator)(  #143 (line in Coconut source)
        toFilePath(name)))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gsubRoute)  #135 (line in Coconut source)


def metadataRoute(func: _coconut.typing.Callable[[Metadata], Routes]) -> Routes:  #149 (line in Coconut source)
    """
    metadataRoute :: (Metadata -> Routes) -> Routes
    """  #152 (line in Coconut source)

    @do  #154 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"RoutesRead": lambda: not TYPE_CHECKING and  #155 (line in Coconut source)
        RoutesRead, "Identifier": lambda: not TYPE_CHECKING and  #156 (line in Coconut source)
        Identifier, "IO": lambda: not TYPE_CHECKING and  #157 (line in Coconut source)
        IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Maybe": lambda: not TYPE_CHECKING and Maybe, "str": lambda: not TYPE_CHECKING and str, "UsedMetadata": lambda: not TYPE_CHECKING and UsedMetadata})  #158 (line in Coconut source)
    async def route(  #155 (line in Coconut source)
        read: RoutesRead,  #156 (line in Coconut source)
        name: Identifier  #157 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]:  #158 (line in Coconut source)
        metadata = await resourceMetadata(read.routesProvider, read.routesUnderlying)  #159 (line in Coconut source)
        path, _ = await _first(func(metadata).alternatives, read, name)  #160 (line in Coconut source)
        return pure((path, True))  #161 (line in Coconut source)


    return Routes(((const(True), route),))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metadataRoute)  #149 (line in Coconut source)


def composeRoutes(first: Routes, second: Routes) -> Routes:  #166 (line in Coconut source)
    """
    composeRoutes :: Routes -> Routes -> Routes
    -- where the second sends an item with the name of the file that the
    --  first one sends it to
    """  #171 (line in Coconut source)

    @do  #173 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"RoutesRead": lambda: not TYPE_CHECKING and  #174 (line in Coconut source)
        RoutesRead, "Identifier": lambda: not TYPE_CHECKING and  #175 (line in Coconut source)
        Identifier, "IO": lambda: not TYPE_CHECKING and  #176 (line in Coconut source)
        IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Maybe": lambda: not TYPE_CHECKING and Maybe, "str": lambda: not TYPE_CHECKING and str, "UsedMetadata": lambda: not TYPE_CHECKING and UsedMetadata})  #177 (line in Coconut source)
    async def route(  #174 (line in Coconut source)
        read: RoutesRead,  #175 (line in Coconut source)
        name: Identifier  #176 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[Maybe[str], UsedMetadata])]:  #177 (line in Coconut source)
        path, used = await _first(first.alternatives, read, name)  #178 (line in Coconut source)
        if not ((isinstance)(path, Just)):  #179 (line in Coconut source)
            return pure((path, used))  #180 (line in Coconut source)
        path2, used2 = await _first(second.alternatives, read, fromFilePath(path.x))  #181 (line in Coconut source)
        return pure((path2, used or used2))  #182 (line in Coconut source)


    return Routes(((const(True), route),))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeRoutes)  #166 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "UsedMetadata",  #188 (line in Coconut source)
    "RoutesRead",  #189 (line in Coconut source)
    "Routes",  #190 (line in Coconut source)
    "runRoutes",  #191 (line in Coconut source)
    "customRoute",  #192 (line in Coconut source)
    "idRoute",  #193 (line in Coconut source)
    "constRoute",  #194 (line in Coconut source)
    "setExtension",  #195 (line in Coconut source)
    "matchRoute",  #196 (line in Coconut source)
    "gsubRoute",  #197 (line in Coconut source)
    "metadataRoute",  #198 (line in Coconut source)
    "composeRoutes"]  #199 (line in Coconut source)
