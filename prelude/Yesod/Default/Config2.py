#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x192f9788

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Default/Config2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Default.Config2: a site's settings, from YAML files and environment
variables (see prelude.Data.Yaml.Config), and running it while it's being
worked on.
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



from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import putStrLn  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #11 (line in Coconut source)
from prelude.Control.Monad.Loops import untilM_  #12 (line in Coconut source)
import prelude.Data.Yaml.Config as _Config  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Yaml.Config")  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Yaml.Config import *  # NOQA (re-exported)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Yaml.Config import _merged  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #16 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #17 (line in Coconut source)
from prelude.Network.Wai import Application  #18 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import Settings  #19 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import getPort  #19 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #19 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #19 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #20 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #21 (line in Coconut source)
from prelude.System.Log.FastLogger import LoggerSet  #22 (line in Coconut source)
from prelude.System.Log.FastLogger import newTimeCache  #22 (line in Coconut source)
from prelude.System.Log.FastLogger import simpleTimeFormat  #22 (line in Coconut source)
from prelude.Text.Read import readMaybe  #23 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #24 (line in Coconut source)


class MergedValue(_coconut.NamedTuple("MergedValue", [("getMergedValue", 'Value')])):  #27 (line in Coconut source)
    """
    newtype MergedValue = MergedValue { getMergedValue :: Value }
    -- a Semigroup of settings: objects are put together, and of anything else
    --  that's in both of them, the first is kept
    """  #32 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('getMergedValue',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        getMergedValue: Value  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMergedValue,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __mappend__(self, other: MergedValue) -> MergedValue:  #34 (line in Coconut source)
        return MergedValue(_merged(self.getMergedValue, other.getMergedValue))  #35 (line in Coconut source)


    #: loadAppSettings :: FromJSON settings => [FilePath] -> [Value] -> EnvUsage -> IO settings
    #: -- the old name of loadYamlSettings

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMergedValue',))  #35 (line in Coconut source)

loadAppSettings = loadYamlSettings  #40 (line in Coconut source)

#: loadAppSettingsArgs :: FromJSON settings => [Value] -> EnvUsage -> IO settings
#: -- the old name of loadYamlSettingsArgs
loadAppSettingsArgs = loadYamlSettingsArgs  #44 (line in Coconut source)

#: configSettingsYml :: FilePath
configSettingsYml = "config/settings.yml"  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _port_in(found: Maybe[str]) -> Maybe[int]:  #50 (line in Coconut source)
    return _coconut_tail_call_of(found.__bind__)(_coconut_complex_partial(readMaybe, {1: int}, 2, ()))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port_in)  #50 (line in Coconut source)


@do  #53 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
async def getDevSettings(settings: Settings) -> IO[Settings]:  #54 (line in Coconut source)
    """
    getDevSettings :: Settings -> IO Settings
    -- on the port that the PORT environment variable says, if there is one. It
    --  prints where that is, or DISPLAY_PORT, for when there's something in
    --  front of it.
    """  #60 (line in Coconut source)
    port = fromMaybe(getPort(settings), _port_in(await lookupEnv("PORT")))  #61 (line in Coconut source)
    shown = fromMaybe(port, _port_in(await lookupEnv("DISPLAY_PORT")))  #62 (line in Coconut source)
    await putStrLn(f"Devel application launched: http://localhost:{shown}")  #63 (line in Coconut source)
    return IO.__pure__(setPort(port, settings))  #64 (line in Coconut source)



@do  #67 (line in Coconut source)
@_coconut_lazy_annotated  #68 (line in Coconut source)
async def develMainHelper(  #68 (line in Coconut source)
    getSettingsApp: IO[(_coconut.typing.Tuple[Settings, Application])]  #69 (line in Coconut source)
    ) -> IO[Unit]:  #70 (line in Coconut source)
    """
    develMainHelper :: IO (Settings, Application) -> IO ()
    -- runs a site until there's a file called yesod-devel/devel-terminate
    """  #74 (line in Coconut source)
    await putStrLn("Starting devel application")  #75 (line in Coconut source)
    settings, app = await getSettingsApp  #76 (line in Coconut source)
    return race_(  #77 (line in Coconut source)
        runSettings(settings, app),  #78 (line in Coconut source)
        (untilM_)(threadDelay(100000), doesFileExist("yesod-devel/devel-terminate")))  #79 (line in Coconut source)



@_coconut_tco  #83 (line in Coconut source)
def makeYesodLogger(loggerSet: LoggerSet) -> IO[Logger]:  #83 (line in Coconut source)
    """
    makeYesodLogger :: LoggerSet -> IO Logger
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(newTimeCache(simpleTimeFormat).__fmap__)(_coconut_partial(Logger, loggerSet))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeYesodLogger)  #83 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "MergedValue",  #91 (line in Coconut source)
    "configSettingsYml",  #92 (line in Coconut source)
    "develMainHelper",  #93 (line in Coconut source)
    "getDevSettings",  #94 (line in Coconut source)
    "loadAppSettings",  #95 (line in Coconut source)
    "loadAppSettingsArgs",  #96 (line in Coconut source)
    "makeYesodLogger"]  #97 (line in Coconut source)
__all__.extend(_Config.__all__)  # NOQA (re-exported; pyright reads this form)  #99 (line in Coconut source)
