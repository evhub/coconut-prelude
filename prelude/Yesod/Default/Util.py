#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xade92cfd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Yesod/Default/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Default.Util: widgets from files that go together, and pages' scripts and
styles as files that browsers can keep.

    #: what makes a widget from templates/NAME.hamlet, .cassius, .julius, and
    #:  .lucius, whichever there are
    widgetFile = widgetFileReload$(def_(WidgetFileSettings))

    getHomeR = defaultLayout(widgetFile("home", globals(), name="Ann"))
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



import os as _os  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import liftIO  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.foldable import sequence_  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.Control.Monad import unless  #19 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFileCautious  #20 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #20 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #21 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #21 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #22 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #22 (line in Coconut source)
from prelude.Text.Cassius import cassiusFile  #23 (line in Coconut source)
from prelude.Text.Cassius import cassiusFileReload  #23 (line in Coconut source)
from prelude.Text.Hamlet import HamletSettings  #24 (line in Coconut source)
from prelude.Text.Hamlet import defaultHamletSettings  #24 (line in Coconut source)
from prelude.Text.Julius import juliusFile  #25 (line in Coconut source)
from prelude.Text.Julius import juliusFileReload  #25 (line in Coconut source)
from prelude.Text.Lucius import luciusFile  #26 (line in Coconut source)
from prelude.Text.Lucius import luciusFileReload  #26 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #27 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #27 (line in Coconut source)
from prelude.Yesod.Core.Widget import toWidget  #28 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamletFileWithSettings  #28 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #32 (line in Coconut source)

@do  #31 (line in Coconut source)
@_coconut_lazy_annotated  #32 (line in Coconut source)
async def addStaticContentExternal(  #32 (line in Coconut source)
    minify: _coconut.typing.Callable[[bytes], Either[T.Any, bytes]],  #33 (line in Coconut source)
    hash_: _coconut.typing.Callable[[bytes], str],  #34 (line in Coconut source)
    staticDir: str,  #35 (line in Coconut source)
    toRoute: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], _coconut_typevar_R_0],  #36 (line in Coconut source)
    extension: str,  #37 (line in Coconut source)
    mime_type: str,  #38 (line in Coconut source)
    content: bytes  #39 (line in Coconut source)
    ) -> HandlerFor[T.Any, Maybe[Either[str, (_coconut.typing.Tuple[_coconut_typevar_R_0, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]]]:  #40 (line in Coconut source)
    """
    addStaticContentExternal ::
        (ByteString -> Either a ByteString) -> (ByteString -> String) -> FilePath
        -> ([Text] -> Route master) -> Text -> Text -> ByteString
        -> HandlerFor master (Maybe (Either Text (Route master, [(Text, Text)])))
    -- for a site's __addStaticContent__, to write pages' scripts and styles to
    --  files in staticDir/tmp, whose names are their hashes, and link to those.
    --  Right, as the first argument, leaves scripts as they are:
    --      def __addStaticContent__(self, *args) = addStaticContentExternal(
    --          Right, base64md5, "static", pieces => StaticR(StaticRoute(pieces)), *args
    --      )
    """  #52 (line in Coconut source)
    name = f"{hash_(content)}.{extension}"  #53 (line in Coconut source)
    folder = _os.path.join(staticDir, "tmp")  #54 (line in Coconut source)
    path = _os.path.join(folder, name)  #55 (line in Coconut source)
    await liftIO(createDirectoryIfMissing(True, folder))  #56 (line in Coconut source)
    there = await liftIO(doesFileExist(path))  #57 (line in Coconut source)
    smaller = (  #58 (line in Coconut source)
        either(const(content), ident, minify(content)) if extension == "js" else content)  #59 (line in Coconut source)
    await liftIO(unless(there, withSinkFileCautious(  #61 (line in Coconut source)
        path, lambda sink: runConduit((_coconut_op_U2e_U7c)(yieldMany([smaller,]), sink)))))  #62 (line in Coconut source)
    return HandlerFor.__pure__(Just(Right((toRoute(["tmp", name]), []))))  #64 (line in Coconut source)



def globFile(kind: str, name: str) -> str:  #67 (line in Coconut source)
    """
    globFile :: String -> String -> FilePath
    -- globFile("hamlet", "home") == "templates/home.hamlet"
    """  #71 (line in Coconut source)
    return f"templates/{name}.{kind}"  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globFile)  #67 (line in Coconut source)


class TemplateLanguage(_coconut.NamedTuple("TemplateLanguage", [("tlRequiresToWidget", 'bool'), ("tlExtension", 'str'), ("tlNoReload", '_coconut.typing.Callable[..., T.Any]'), ("tlReload", '_coconut.typing.Callable[..., T.Any]')])):  #75 (line in Coconut source)
    """
    data TemplateLanguage = TemplateLanguage
        { tlRequiresToWidget :: Bool
        , tlExtension :: String
        , tlNoReload :: FilePath -> Q Exp
        , tlReload :: FilePath -> Q Exp
        }
    -- a kind of template that can be part of a widget: whether what it makes
    --  has to go through toWidget, the end of its files' names, and what runs
    --  one, given its path and then the scopes that it finds names in
    """  #91 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('tlRequiresToWidget', 'tlExtension', 'tlNoReload', 'tlReload')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        tlRequiresToWidget: bool  #75 (line in Coconut source)
        tlExtension: str  #75 (line in Coconut source)
        tlNoReload: _coconut.typing.Callable[..., T.Any]  #75 (line in Coconut source)
        tlReload: _coconut.typing.Callable[..., T.Any]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tlRequiresToWidget, tlExtension, tlNoReload, tlReload,) = _coconut.data_field_getters(4)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tlRequiresToWidget', 'tlExtension', 'tlNoReload', 'tlReload'))  #75 (line in Coconut source)

def defaultTemplateLanguages(settings: HamletSettings) -> _coconut.typing.Sequence[TemplateLanguage]:  #94 (line in Coconut source)
    """
    defaultTemplateLanguages :: HamletSettings -> [TemplateLanguage]
    """  #97 (line in Coconut source)
    _coconut_where_hamlet_0 = _coconut_partial(whamletFileWithSettings, settings)  #104 (line in Coconut source)


    return [  #98 (line in Coconut source)
        TemplateLanguage(False, "hamlet", _coconut_where_hamlet_0, _coconut_where_hamlet_0),  #99 (line in Coconut source)
        TemplateLanguage(True, "cassius", cassiusFile, cassiusFileReload),  #100 (line in Coconut source)
        TemplateLanguage(True, "julius", juliusFile, juliusFileReload),  #101 (line in Coconut source)
        TemplateLanguage(True, "lucius", luciusFile, luciusFileReload)]  #102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultTemplateLanguages)  #94 (line in Coconut source)


class WidgetFileSettings(_coconut.NamedTuple("WidgetFileSettings", [("wfsLanguages", '_coconut.typing.Callable[[HamletSettings], _coconut.typing.Sequence[TemplateLanguage]]'), ("wfsHamletSettings", 'HamletSettings')])):  #107 (line in Coconut source)
    """
    data WidgetFileSettings = WidgetFileSettings
        { wfsLanguages :: HamletSettings -> [TemplateLanguage]
        , wfsHamletSettings :: HamletSettings
        }
    """  #116 (line in Coconut source)

    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('wfsLanguages', 'wfsHamletSettings')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        wfsLanguages: _coconut.typing.Callable[[HamletSettings], _coconut.typing.Sequence[TemplateLanguage]]  #107 (line in Coconut source)
        wfsHamletSettings: HamletSettings  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wfsLanguages, wfsHamletSettings,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        wfsLanguages: _coconut.typing.Callable[[HamletSettings], _coconut.typing.Sequence[TemplateLanguage]]=defaultTemplateLanguages,  #108 (line in Coconut source)
        wfsHamletSettings: HamletSettings=defaultHamletSettings):  #109 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (wfsLanguages, wfsHamletSettings))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #107 (line in Coconut source)
        _field_defaults = {"wfsLanguages": __new__.__defaults__[0], "wfsHamletSettings": __new__.__defaults__[1]}  #107 (line in Coconut source)

    @staticmethod  #118 (line in Coconut source)
    def __def__() -> WidgetFileSettings:  #119 (line in Coconut source)
        return WidgetFileSettings()  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wfsLanguages', 'wfsHamletSettings'))  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _combine(  #122 (line in Coconut source)
    func: str,  #123 (line in Coconut source)
    reloads: bool,  #124 (line in Coconut source)
    settings: WidgetFileSettings,  #125 (line in Coconut source)
    name: str,  #126 (line in Coconut source)
    scopes: T.Tuple[T.Any, ...],  #127 (line in Coconut source)
    names: T.Mapping[str, T.Any]  #128 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #129 (line in Coconut source)
    _coconut_where_found_0 = [  #141 (line in Coconut source)
        (language, path)  #142 (line in Coconut source)
        for language in settings.wfsLanguages(settings.wfsHamletSettings)  #143 (line in Coconut source)
        for path in (globFile(language.tlExtension, name),)  #144 (line in Coconut source)
        if _os.path.isfile(path)]  #145 (line in Coconut source)


    if _coconut_where_found_0:  #130 (line in Coconut source)
        return _coconut_tail_call_of(WidgetFor.resolve)(sequence_(  #130 (line in Coconut source)
            (toWidget(made) if language.tlRequiresToWidget else made  #131 (line in Coconut source)
            for language, path in  #132 (line in Coconut source)
            _coconut_where_found_0 for made in (  #133 (line in Coconut source)
                (language.tlReload if reloads else language.tlNoReload)(  #134 (line in Coconut source)
                    path, *scopes, **names),))))  #135 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #138 (line in Coconut source)
        f"Called {func} on {name!r}, but no templates were found.")  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #122 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def widgetFileNoReload(  #149 (line in Coconut source)
    settings: WidgetFileSettings,  #150 (line in Coconut source)
    name: str, /,  #151 (line in Coconut source)
    *scopes: T.Any,  #153 (line in Coconut source)
    **names: T.Any  #154 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #155 (line in Coconut source)
    """
    widgetFileNoReload :: WidgetFileSettings -> FilePath -> Q Exp
    -- a widget from the files in templates/ with this name. They find names in
    --  the scopes, which are dicts such as globals(), and the keyword arguments.
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_combine)("widgetFileNoReload", False, settings, name, scopes, names)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widgetFileNoReload)  #149 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def widgetFileReload(  #164 (line in Coconut source)
    settings: WidgetFileSettings,  #165 (line in Coconut source)
    name: str, /,  #166 (line in Coconut source)
    *scopes: T.Any,  #168 (line in Coconut source)
    **names: T.Any  #169 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #170 (line in Coconut source)
    """
    widgetFileReload :: WidgetFileSettings -> FilePath -> Q Exp
    -- widgetFileNoReload, which reads the styles and scripts again each time
    --  that the widget is used, for while a site is being worked on
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_combine)("widgetFileReload", True, settings, name, scopes, names)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widgetFileReload)  #164 (line in Coconut source)


__all__ = [  #179 (line in Coconut source)
    "TemplateLanguage",  #180 (line in Coconut source)
    "WidgetFileSettings",  #181 (line in Coconut source)
    "addStaticContentExternal",  #182 (line in Coconut source)
    "defaultTemplateLanguages",  #183 (line in Coconut source)
    "globFile",  #184 (line in Coconut source)
    "widgetFileNoReload",  #185 (line in Coconut source)
    "widgetFileReload"]  #186 (line in Coconut source)
