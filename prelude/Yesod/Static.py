#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93216c4e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Yesod/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Static (the yesod-static package): a subsite that serves the files of a
folder, in a way that lets browsers keep them for as long as they don't change.

    files = staticFiles("static")

    @mkYesodData('''
    /        HomeR   GET
    /static  StaticR Static getStatic
    ''')
    union AppRoute:
        data HomeR()
        data StaticR(route: StaticRoute)

    @mkYesodDispatch(AppRoute, globals())
    data App(getStatic: Static) from Yesod

    def getHomeR() -> HandlerFor[App, Html] =
        defaultLayout(addStylesheet(StaticR(files.css_site_css)))

    static("static").__bind__(files => warp(3000, App(files))) |> unIO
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



import base64 as _base64  #24 (line in Coconut source)
import hashlib as _hashlib  #25 (line in Coconut source)
import os as _os  #26 (line in Coconut source)
import re as _re  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.foldable import mapM_  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.io import unIO  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Network.Wai.Application.Static import staticApp  #33 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #34 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import embeddedSettings  #35 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Filesystem import webAppSettingsWithLookup  #36 (line in Coconut source)
from prelude.WaiAppStatic.Types import StaticSettings  #37 (line in Coconut source)
from prelude.Yesod.Core.Handler import sendWaiApplication  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #39 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodSubRunnerEnv  #39 (line in Coconut source)
from prelude.Yesod.Core.Widget import addScript  #40 (line in Coconut source)
from prelude.Yesod.Core.Widget import addStylesheet  #40 (line in Coconut source)


class StaticRoute(_coconut.NamedTuple("StaticRoute", [("pieces", '_coconut.typing.Sequence[str]'), ("query", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')])):  #43 (line in Coconut source)
    """
    data Route Static = StaticRoute [Text] [(Text, Text)]
    -- a file, and what makes its address another one when it changes
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('pieces', 'query')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        pieces: _coconut.typing.Sequence[str]  #43 (line in Coconut source)
        query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces, query,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls, pieces: _coconut.typing.Sequence[str], query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pieces, query))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #43 (line in Coconut source)
        _field_defaults = {"query": __new__.__defaults__[0]}  #43 (line in Coconut source)

    def __renderRoute__(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]):  #48 (line in Coconut source)
        return (self.pieces, self.query)  #48 (line in Coconut source)


    def __routeAttrs__(self) -> T.AbstractSet[str]:  #50 (line in Coconut source)
        return frozenset()  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __parseRoute__(path: (_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])) -> Maybe[StaticRoute]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Just)(StaticRoute(*path))  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces', 'query'))  #54 (line in Coconut source)

class Static(_coconut.NamedTuple("Static", [("settings", 'StaticSettings')])):  #57 (line in Coconut source)
    """
    newtype Static = Static StaticSettings
    -- the subsite. Its settings are from prelude.WaiAppStatic.
    """  #61 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('settings',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        settings: StaticSettings  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    def __yesodSubDispatch__(self, env: YesodSubRunnerEnv) -> Application:  #63 (line in Coconut source)
        _coconut_where_handler_0 = sendWaiApplication(staticApp(self.settings))  #65 (line in Coconut source)

        @_coconut_tco  #67 (line in Coconut source)
        def _coconut_where_dispatch_0(req: T.Any, respond: T.Any) -> T.Any:  #67 (line in Coconut source)
            return _coconut_tail_call_of(env.ysreParentRunner(  #68 (line in Coconut source)
                _coconut_where_handler_0,  #69 (line in Coconut source)
                env.ysreParentEnv,  #70 (line in Coconut source)
                Just(env.ysreToParentRoute(StaticRoute(req.pathInfo, []))))  #71 (line in Coconut source)
                )(req, respond)  #72 (line in Coconut source)


        # The files of a folder:


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_dispatch_0, None, lambda: {"T": lambda: T})  #67 (line in Coconut source)


        return T.cast(T.Any, _coconut_where_dispatch_0)  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #68 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def static(folder: str) -> IO[Static]:  #78 (line in Coconut source)
    """
    static :: FilePath -> IO Static
    -- goes by what the files are now, so the program has to start again if they
    --  change
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _static(folder, _remembered(_hashes(folder))))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(static)  #78 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def staticDevel(folder: str) -> IO[Static]:  #87 (line in Coconut source)
    """
    staticDevel :: FilePath -> IO Static
    -- for while the files are being worked on: browsers don't keep those that
    --  have changed since they were first asked for
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _static(folder, _while_unchanged(_hashes(folder), {})))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticDevel)  #87 (line in Coconut source)


def embed(folder: str) -> Static:  #96 (line in Coconut source)
    """
    embed :: FilePath -> Q Exp
    -- reads all of the files right away, and serves them from memory
    """  #100 (line in Coconut source)
    return Static(embeddedSettings([  #101 (line in Coconut source)
        ("/".join(pieces), _read(_path_of(folder, pieces)))  #102 (line in Coconut source)
        for pieces in unIO(getFileListPieces(folder))]))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #96 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    _Lookup = _coconut.TypeAliasType("_Lookup", '_coconut.typing.Callable[[str], IO[Maybe[bytes]]]')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _Lookup = _coconut_type_alias('_Lookup', '_coconut.typing.Callable[[str], IO[Maybe[bytes]]]', _coconut.globals())  #107 (line in Coconut source)



def _static(folder: str, lookup: _Lookup) -> Static:  #110 (line in Coconut source)
    return Static(webAppSettingsWithLookup(folder, lookup))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_static)  #110 (line in Coconut source)


def _remembered(hashes: T.Mapping[str, bytes]) -> _Lookup:  #114 (line in Coconut source)
    return lambda path: IO.__pure__(Just(hashes[path]) if path in hashes else nothing)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remembered)  #114 (line in Coconut source)


def _while_unchanged(  #118 (line in Coconut source)
    hashes: T.Mapping[str, bytes],  #119 (line in Coconut source)
    times: T.Dict[str, float]  #120 (line in Coconut source)
    ) -> _Lookup:  #121 (line in Coconut source)
    return lambda path: IO(lambda: (  #122 (line in Coconut source)
        Just(hashes[path])  #123 (line in Coconut source)
        if path in hashes and _is_first(times, path, _os.path.getmtime(path))  #124 (line in Coconut source)
        else nothing))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_while_unchanged)  #118 (line in Coconut source)


def _is_first(times: T.Dict[str, float], path: str, now: float) -> bool:  #129 (line in Coconut source)
    """Whether a file's time is the one that it had when it was first asked for."""  #130 (line in Coconut source)
    return times.setdefault(path, now) == now  # NOQA (remembers it)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_first)  #129 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _hashes(folder: str) -> T.Mapping[str, bytes]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #134 (line in Coconut source)
        path: base64md5(_read(path)).encode()  #135 (line in Coconut source)
        for pieces in unIO(getFileListPieces(folder))  #136 (line in Coconut source)
        for path in [_path_of(folder, pieces),]})  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashes)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _path_of(folder: str, pieces: _coconut.typing.Sequence[str]) -> str:  #141 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(folder, *pieces)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_of)  #141 (line in Coconut source)


def _read(path: str) -> bytes:  #144 (line in Coconut source)
    with open(path, "rb") as file:  #145 (line in Coconut source)
        return file.read()  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def getFileListPieces(folder: str) -> IO[_coconut.typing.Sequence[_coconut.typing.Sequence[str]]]:  #149 (line in Coconut source)
    """
    getFileListPieces :: FilePath -> IO [[String]]
    -- the files of a folder and of those inside it, but not those whose names
    --  start with a dot, or what's in a folder called tmp
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _files_in(folder, []))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileListPieces)  #149 (line in Coconut source)


def _files_in(folder: str, before: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[str]]:  #158 (line in Coconut source)
    _coconut_where_names_0 = [  #160 (line in Coconut source)
        name  #161 (line in Coconut source)
        for name in sorted(_os.listdir(folder))  #162 (line in Coconut source)
        if name != "tmp" and not name.startswith(".")]  #163 (line in Coconut source)
    _coconut_where_files_0 = [  #165 (line in Coconut source)
        [*before, name]  #166 (line in Coconut source)
        for name in  #167 (line in Coconut source)
        _coconut_where_names_0 if _os.path.isfile(_os.path.join(folder, name))]  #168 (line in Coconut source)
    _coconut_where_inside_0 = [  #170 (line in Coconut source)
        file  #171 (line in Coconut source)
        for name in  #172 (line in Coconut source)
        _coconut_where_names_0 if _os.path.isdir(_os.path.join(folder, name))  #173 (line in Coconut source)
        for file in _files_in(_os.path.join(folder, name), [*before, name])]  #174 (line in Coconut source)


    return _coconut_where_files_0 + _coconut_where_inside_0  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_files_in)  #158 (line in Coconut source)


def base64md5(contents: bytes) -> str:  #178 (line in Coconut source)
    """
    base64md5 :: L.ByteString -> String
    -- the first 8 characters of a hash, which can be in an address

    base64md5(b"") == "1B2M2Y8A"
    """  #184 (line in Coconut source)
    return _base64.urlsafe_b64encode(_hashlib.md5(contents).digest()).decode()[:8]  #185 (line in Coconut source)


# Names for files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(base64md5)  #178 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #191 (line in Coconut source)
if TYPE_CHECKING:  #191 (line in Coconut source)
    class _coconut_data_fields_StaticFiles(_coconut.typing.Tuple['T.Mapping[str, _coconut_typevar_R_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #191 (line in Coconut source)
        __match_args__ = ('routes',)  #191 (line in Coconut source)
        def __new__(cls, routes: 'T.Mapping[str, _coconut_typevar_R_0]'):  #191 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def routes(self) -> 'T.Mapping[str, _coconut_typevar_R_0]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    class _coconut_data_fields_StaticFiles(_coconut.NamedTuple("StaticFiles", [("routes", 'T.Mapping[str, _coconut_typevar_R_0]')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #191 (line in Coconut source)
        __slots__ = ()  #191 (line in Coconut source)
class StaticFiles(_coconut_data_fields_StaticFiles[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_R_0]):  #191 (line in Coconut source)
    """
    The routes of files, as attributes, whose names are the files' paths with
    an underscore for anything but a letter or a digit: js/jquery-3.js is
    files.js_jquery_3_js. If that doesn't start with a small letter, there's an
    underscore before it. (In Haskell, each of them is a variable of a module.)
    """  #197 (line in Coconut source)

    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('routes',)  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        routes: T.Mapping[str, _coconut_typevar_R_0]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)

    def __getattr__(self, name: str) -> _coconut_typevar_R_0:  #199 (line in Coconut source)
        if name.startswith("__") or name not in self.routes:  #200 (line in Coconut source)
            raise AttributeError(f"no static file is called {name}")  #201 (line in Coconut source)
        return self.routes[name]  #202 (line in Coconut source)


    def __dir__(self) -> _coconut.typing.Sequence[str]:  #204 (line in Coconut source)
        return [*super().__dir__(), *self.routes]  #204 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #204 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def staticFiles(folder: str) -> StaticFiles[StaticRoute]:  #207 (line in Coconut source)
    """
    staticFiles :: FilePath -> Q [Dec]
    -- the routes of all of a folder's files, whose queries change when they do.
    --  This reads the files right away, as Haskell does when it compiles.
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_named)(folder, [(pieces, pieces) for pieces in unIO(getFileListPieces(folder))])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticFiles)  #207 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def staticFilesList(folder: str, files: _coconut.typing.Sequence[str]) -> StaticFiles[StaticRoute]:  #216 (line in Coconut source)
    """
    staticFilesList :: FilePath -> [FilePath] -> Q [Dec]
    -- the routes of some files

    staticFilesList("static", ["js/jquery.js", "css/normalize.css"])
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_named)(folder, [(file.split("/"), file.split("/")) for file in files])  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticFilesList)  #216 (line in Coconut source)


def publicFiles(folder: str) -> StaticFiles[StaticRoute]:  #226 (line in Coconut source)
    """
    publicFiles :: FilePath -> Q [Dec]
    -- as staticFiles, without a query that changes with the file
    """  #230 (line in Coconut source)
    return StaticFiles(frozendict({  #231 (line in Coconut source)
        nameOfFile(pieces): StaticRoute(pieces, [])  #232 (line in Coconut source)
        for pieces in unIO(getFileListPieces(folder))}))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publicFiles)  #226 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def staticFilesMap(folder: str, files: T.Mapping[str, str]) -> StaticFiles[StaticRoute]:  #237 (line in Coconut source)
    """
    staticFilesMap :: FilePath -> Map FilePath FilePath -> Q [Dec]
    -- the routes of some files, by other names, such as ones that don't change
    --  with a version: fd{"js/jquery.js": "js/jquery-3.7.1.min.js"}
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_named)(  #243 (line in Coconut source)
        folder, [(name.split("/"), file.split("/")) for name, file in files.items()])  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticFilesMap)  #237 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def staticFilesMergeMap(  #248 (line in Coconut source)
    folder: str,  #249 (line in Coconut source)
    files: T.Mapping[str, str]  #250 (line in Coconut source)
    ) -> StaticFiles[StaticRoute]:  #251 (line in Coconut source)
    """
    staticFilesMergeMap :: FilePath -> Map FilePath FilePath -> Q [Dec]
    -- the routes of all of a folder's files, some of them by other names
    """  #255 (line in Coconut source)
    _coconut_where_renamed_0 = frozenset(files.values())  #257 (line in Coconut source)
    _coconut_where_others_0 = [  #258 (line in Coconut source)
        file  #259 (line in Coconut source)
        for pieces in unIO(getFileListPieces(folder))  #260 (line in Coconut source)
        for file in ["/".join(pieces),]  #261 (line in Coconut source)
        if file not in _coconut_where_renamed_0]  #262 (line in Coconut source)


    return _coconut_tail_call_of(staticFilesMap)(folder, {**files, **{file: file for file in _coconut_where_others_0}})  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticFilesMergeMap)  #248 (line in Coconut source)


def _named(folder: str, files: _coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[str]]))]) -> StaticFiles[StaticRoute]:  #266 (line in Coconut source)
    return StaticFiles(frozendict({  #267 (line in Coconut source)
        nameOfFile(name): StaticRoute(  #268 (line in Coconut source)
            pieces, [("etag", base64md5(_read(_path_of(folder, pieces)))),])  #269 (line in Coconut source)
        for name, pieces in files}))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #266 (line in Coconut source)


def nameOfFile(pieces: _coconut.typing.Sequence[str]) -> str:  #275 (line in Coconut source)
    """The name that a file has in a StaticFiles."""  #276 (line in Coconut source)
    _coconut_where_name_0 = _re.sub("[^A-Za-z0-9]", "_", "_".join(pieces))  #278 (line in Coconut source)


    # Several files in one:


    return _coconut_where_name_0 if _re.match("[a-z]", _coconut_where_name_0) else "_" + _coconut_where_name_0  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOfFile)  #275 (line in Coconut source)


class CombineSettings(_coconut.NamedTuple("CombineSettings", [("csStaticDir", 'str'), ("csCssPostProcess", '_coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]'), ("csJsPostProcess", '_coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]'), ("csCssPreProcess", '_coconut.typing.Callable[[str], IO[str]]'), ("csJsPreProcess", '_coconut.typing.Callable[[str], IO[str]]'), ("csCombinedFolder", 'str')])):  #284 (line in Coconut source)
    """
    data CombineSettings = CombineSettings
        { csStaticDir :: FilePath
        , csCssPostProcess :: [FilePath] -> L.ByteString -> IO L.ByteString
        , csJsPostProcess :: [FilePath] -> L.ByteString -> IO L.ByteString
        , csCssPreProcess :: TL.Text -> IO TL.Text
        , csJsPreProcess :: TL.Text -> IO TL.Text
        , csCombinedFolder :: FilePath
        }
    -- where files are, what to do to them once they're together (to make them
    --  smaller, say) and before that, and the folder to put them in
    """  #305 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('csStaticDir', 'csCssPostProcess', 'csJsPostProcess', 'csCssPreProcess', 'csJsPreProcess', 'csCombinedFolder')  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        csStaticDir: str  #284 (line in Coconut source)
        csCssPostProcess: _coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]  #284 (line in Coconut source)
        csJsPostProcess: _coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]  #284 (line in Coconut source)
        csCssPreProcess: _coconut.typing.Callable[[str], IO[str]]  #284 (line in Coconut source)
        csJsPreProcess: _coconut.typing.Callable[[str], IO[str]]  #284 (line in Coconut source)
        csCombinedFolder: str  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (csStaticDir, csCssPostProcess, csJsPostProcess, csCssPreProcess, csJsPreProcess, csCombinedFolder,) = _coconut.data_field_getters(6)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    def __new__(cls,  #284 (line in Coconut source)
        csStaticDir: str="static",  #285 (line in Coconut source)
        csCssPostProcess: _coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]=lambda _, css: IO.__pure__(css),  #286 (line in Coconut source)
        csJsPostProcess: _coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]=lambda _, js: IO.__pure__(js),  #287 (line in Coconut source)
        csCssPreProcess: _coconut.typing.Callable[[str], IO[str]]=lambda css: IO.__pure__(  #288 (line in Coconut source)
            css.replace("'/static/", "'../").replace("\"/static/", "\"../")),  #289 (line in Coconut source)
        csJsPreProcess: _coconut.typing.Callable[[str], IO[str]]=lambda js: IO.__pure__(js),  #291 (line in Coconut source)
        csCombinedFolder: str="combined"):  #292 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (csStaticDir, csCssPostProcess, csJsPostProcess, csCssPreProcess, csJsPreProcess, csCombinedFolder))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #284 (line in Coconut source)
        _field_defaults = {"csStaticDir": __new__.__defaults__[0], "csCssPostProcess": __new__.__defaults__[1], "csJsPostProcess": __new__.__defaults__[2], "csCssPreProcess": __new__.__defaults__[3], "csJsPreProcess": __new__.__defaults__[4], "csCombinedFolder": __new__.__defaults__[5]}  #284 (line in Coconut source)

    @staticmethod  #306 (line in Coconut source)
    def __def__() -> CombineSettings:  #307 (line in Coconut source)
        return CombineSettings()  #307 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('csStaticDir', 'csCssPostProcess', 'csJsPostProcess', 'csCssPreProcess', 'csJsPreProcess', 'csCombinedFolder'))  #307 (line in Coconut source)

def _combined(  #310 (line in Coconut source)
    settings: CombineSettings,  #311 (line in Coconut source)
    routes: _coconut.typing.Sequence[StaticRoute],  #312 (line in Coconut source)
    extension: str,  #313 (line in Coconut source)
    before: _coconut.typing.Callable[[str], IO[str]],  #314 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut.typing.Sequence[str], bytes], IO[bytes]]  #315 (line in Coconut source)
    ) -> StaticRoute:  #316 (line in Coconut source)
    """Puts files together in a new one, and gives its route."""  #317 (line in Coconut source)
    paths = [_path_of(settings.csStaticDir, route.pieces) for route in routes]  #318 (line in Coconut source)
    text = "".join([_read(path).decode("utf-8", "replace") for path in paths])  #319 (line in Coconut source)
    contents = unIO(after(paths, unIO(before(text)).encode()))  #320 (line in Coconut source)
    pieces = [  #321 (line in Coconut source)
        *settings.csCombinedFolder.split("/"), f"{base64md5(contents)}.{extension}"]  #322 (line in Coconut source)
    path = _path_of(settings.csStaticDir, pieces)  #324 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path), exist_ok=True)  #325 (line in Coconut source)
    with open(path, "wb") as file:  #326 (line in Coconut source)
        file.write(contents)  #327 (line in Coconut source)
    return StaticRoute(pieces, [])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #310 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def combineStylesheets_(  #331 (line in Coconut source)
    development: bool,  #332 (line in Coconut source)
    settings: CombineSettings,  #333 (line in Coconut source)
    toRoute: _coconut.typing.Callable[[StaticRoute], T.Any],  #334 (line in Coconut source)
    routes: _coconut.typing.Sequence[StaticRoute]  #335 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #336 (line in Coconut source)
    """
    combineStylesheets' :: Bool -> CombineSettings -> Name -> [Route Static] -> Q Exp
    -- a widget that adds some stylesheets: each of them in development, or else
    --  one with all of them in it, which is made right away. So make the widget
    --  once, for the module, rather than in a handler.

    combineStylesheets_(development, CombineSettings(), StaticR, [
        files.css_normalize_css, files.css_site_css
    ])
    """  #346 (line in Coconut source)
    if development:  #349 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(_coconut_base_compose(toRoute, (addStylesheet, 0, False)), routes)  #348 (line in Coconut source)
    return _coconut_tail_call_of(addStylesheet)(toRoute(_combined(  #350 (line in Coconut source)
            settings,  #351 (line in Coconut source)
            routes,  #352 (line in Coconut source)
            "css",  #353 (line in Coconut source)
            settings.csCssPreProcess,  #354 (line in Coconut source)
            settings.csCssPostProcess)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineStylesheets_)  #331 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def combineScripts_(  #360 (line in Coconut source)
    development: bool,  #361 (line in Coconut source)
    settings: CombineSettings,  #362 (line in Coconut source)
    toRoute: _coconut.typing.Callable[[StaticRoute], T.Any],  #363 (line in Coconut source)
    routes: _coconut.typing.Sequence[StaticRoute]  #364 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #365 (line in Coconut source)
    """
    combineScripts' :: Bool -> CombineSettings -> Name -> [Route Static] -> Q Exp
    -- as combineStylesheets_, for scripts
    """  #369 (line in Coconut source)
    if development:  #372 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(_coconut_base_compose(toRoute, (addScript, 0, False)), routes)  #371 (line in Coconut source)
    return _coconut_tail_call_of(addScript)(toRoute(_combined(  #373 (line in Coconut source)
            settings,  #374 (line in Coconut source)
            routes,  #375 (line in Coconut source)
            "js",  #376 (line in Coconut source)
            settings.csJsPreProcess,  #377 (line in Coconut source)
            settings.csJsPostProcess)))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineScripts_)  #360 (line in Coconut source)


__all__ = [  #383 (line in Coconut source)
    "base64md5",  #384 (line in Coconut source)
    "combineScripts_",  #385 (line in Coconut source)
    "CombineSettings",  #386 (line in Coconut source)
    "combineStylesheets_",  #387 (line in Coconut source)
    "embed",  #388 (line in Coconut source)
    "getFileListPieces",  #389 (line in Coconut source)
    "nameOfFile",  #390 (line in Coconut source)
    "publicFiles",  #391 (line in Coconut source)
    "Static",  #392 (line in Coconut source)
    "static",  #393 (line in Coconut source)
    "staticDevel",  #394 (line in Coconut source)
    "StaticFiles",  #395 (line in Coconut source)
    "staticFiles",  #396 (line in Coconut source)
    "staticFilesList",  #397 (line in Coconut source)
    "staticFilesMap",  #398 (line in Coconut source)
    "staticFilesMergeMap",  #399 (line in Coconut source)
    "StaticRoute"]  #400 (line in Coconut source)
