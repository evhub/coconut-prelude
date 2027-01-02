#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa05b276d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/EmbeddedStatic/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.EmbeddedStatic (of the yesod-static package): a subsite whose files are
made when the program starts, by generators, and served from memory. In
development, they're made again for each request instead.

    files = mkEmbeddedStatic(development, [
        embedDir("static"),
        concatFilesWith("js/all.js", uglifyJs, ["js/jquery.js", "js/site.js"]),
    ])

    @mkYesodData('''
    /        HomeR   GET
    /static  StaticR EmbeddedStatic getStatic
    ''')
    union AppRoute:
        data HomeR()
        data StaticR(route: EmbeddedStaticRoute)

    @mkYesodDispatch(AppRoute, globals())
    data App(getStatic: EmbeddedStatic) from Yesod:
        def __addStaticContent__(self, extension, mime_type, contents) =
            embedStaticContent(.getStatic, StaticR, Right)(extension, mime_type, contents)

    def getHomeR() -> HandlerFor[App, Html] =
        defaultLayout(addScript(StaticR(files.files.js_all_js)))

    warp(3000, App(files)) |> unIO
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)

from prelude.base.io import unIO  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.Data.IORef import newIORef  #34 (line in Coconut source)
from prelude.Network.Wai.Application.Static import staticApp  #35 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import mkSettings  #36 (line in Coconut source)
import prelude.Yesod.EmbeddedStatic.Generators as _Generators  #37 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.EmbeddedStatic.Generators")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Generators import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import AddStaticContent  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import develApp  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import devEmbed  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import EmbeddedResourceR  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import EmbeddedStatic  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import EmbeddedStaticRoute  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import EmbeddedWidgetR  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import prodEmbed  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Internal import staticContentHelper  #39 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Entry  #50 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Generator  #50 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Location  #50 (line in Coconut source)
from prelude.Yesod.Static import StaticFiles  #51 (line in Coconut source)

#: embeddedResourceR :: [Text] -> [(Text, Text)] -> Route EmbeddedStatic
embeddedResourceR = EmbeddedResourceR  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def mkEmbeddedStatic(development: bool, generators: _coconut.typing.Sequence[Generator]) -> EmbeddedStatic:  #57 (line in Coconut source)
    """
    mkEmbeddedStatic :: Bool -> String -> [Generator] -> Q [Dec]
    -- runs the generators right away, as Haskell does when it compiles
    """  #61 (line in Coconut source)
    _coconut_where_entries_0 = [entry for generator in generators for entry in unIO(generator)]  #63 (line in Coconut source)
    _coconut_where_embed_0 = devEmbed if development else prodEmbed  #64 (line in Coconut source)
    _coconut_where_computed_0 = [unIO(_coconut_where_embed_0(entry)) for entry in _coconut_where_entries_0]  #65 (line in Coconut source)
    _coconut_where_settings_0 = (  #66 (line in Coconut source)
        (mkSettings)(  #70 (line in Coconut source)
        (list)(  #69 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.cStEntry) if TYPE_CHECKING else _coconut.operator.attrgetter("cStEntry")), _coconut_where_computed_0))))  #68 (line in Coconut source)
    _coconut_where_extra_0 = [  #72 (line in Coconut source)
        entry.ebDevelExtraFiles.x  #73 (line in Coconut source)
        for entry in _coconut_where_entries_0 if  #74 (line in Coconut source)
        (isinstance)(entry.ebDevelExtraFiles, Just)]  #75 (line in Coconut source)
    _coconut_where_app_0 = develApp(_coconut_where_settings_0, _coconut_where_extra_0) if development else staticApp(_coconut_where_settings_0)  #77 (line in Coconut source)
    _coconut_where_files_0 = StaticFiles(frozendict({  #78 (line in Coconut source)
        entry.cName.x: entry.cLink  #79 (line in Coconut source)
        for entry in _coconut_where_computed_0 if  #80 (line in Coconut source)
        (isinstance)(entry.cName, Just)}))  #81 (line in Coconut source)


    return _coconut_tail_call_of(EmbeddedStatic)(_coconut_where_app_0, unIO(newIORef(frozendict())), _coconut_where_files_0)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEmbeddedStatic)  #57 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def embedStaticContent(  #85 (line in Coconut source)
    getStatic: _coconut.typing.Callable[[T.Any], EmbeddedStatic],  #86 (line in Coconut source)
    toRoute: _coconut.typing.Callable[[EmbeddedStaticRoute], T.Any],  #87 (line in Coconut source)
    minify: _coconut.typing.Callable[[bytes], Either[T.Any, bytes]]  #88 (line in Coconut source)
    ) -> AddStaticContent:  #89 (line in Coconut source)
    """
    embedStaticContent ::
        (site -> EmbeddedStatic) -> (Route EmbeddedStatic -> Route site)
        -> (ByteString -> Either a ByteString) -> AddStaticContent site
    -- for a site's __addStaticContent__: pages' scripts and styles, which are
    --  served from memory too. Right, as the last argument, leaves scripts as
    --  they are.
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(staticContentHelper)(getStatic, toRoute, minify)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedStaticContent)  #85 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "AddStaticContent",  #102 (line in Coconut source)
    "embeddedResourceR",  #103 (line in Coconut source)
    "EmbeddedResourceR",  #104 (line in Coconut source)
    "EmbeddedStatic",  #105 (line in Coconut source)
    "EmbeddedStaticRoute",  #106 (line in Coconut source)
    "EmbeddedWidgetR",  #107 (line in Coconut source)
    "embedStaticContent",  #108 (line in Coconut source)
    "Entry",  #109 (line in Coconut source)
    "Generator",  #110 (line in Coconut source)
    "Location",  #111 (line in Coconut source)
    "mkEmbeddedStatic"]  #112 (line in Coconut source)
__all__.extend(_Generators.__all__)  # NOQA (re-exported; pyright reads this form)  #114 (line in Coconut source)
