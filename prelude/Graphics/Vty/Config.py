#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88c1f5b6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Graphics/Vty/Config.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Config: a user's own settings, from ~/.vty/config, or the file
that the environment variable VTY_CONFIG_FILE names. Each line is one of

    map _ "\\ESC[B" KDown [MShift]     -- what a terminal sends for a key
    map "xterm" "\\ESC[B" KDown []     -- (or only one kind of terminal)
    debugLog "vty.log"                -- where to write the events that are read
    colorMode "FullColor"             -- which colors it can show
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



import os as _os  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.read import lex  #16 (line in Coconut source)
from prelude.base.read import reads  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Maybe import isJust  #18 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  #19 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #20 (line in Coconut source)
from prelude.System.Directory import getAppUserDataDirectory  #21 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #22 (line in Coconut source)
from prelude.Text.Read import readMaybe  #23 (line in Coconut source)

#: type InputMap = [(Maybe String, String, Event)] -- for which terminal (Nothing is any), what it sends, and what it is
if TYPE_CHECKING:  #26 (line in Coconut source)
    InputMap = _coconut.TypeAliasType("InputMap", 'T.Tuple[(_coconut.typing.Tuple[Maybe[str], bytes, Event]), ...]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    InputMap = _coconut_type_alias('InputMap', 'T.Tuple[(_coconut.typing.Tuple[Maybe[str], bytes, Event]), ...]', _coconut.globals())  #26 (line in Coconut source)



class VtyUserConfig(_coconut.NamedTuple("VtyUserConfig", [("configDebugLog", 'Maybe[str]'), ("configInputMap", 'InputMap'), ("configPreferredColorMode", 'Maybe[ColorMode]')])):  #29 (line in Coconut source)
    """
    data VtyUserConfig = VtyUserConfig {configDebugLog :: Maybe FilePath, configInputMap :: InputMap,
        configPreferredColorMode :: Maybe ColorMode}
    instance Monoid VtyUserConfig -- the later of two takes precedence
    """  #38 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('configDebugLog', 'configInputMap', 'configPreferredColorMode')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        configDebugLog: Maybe[str]  #29 (line in Coconut source)
        configInputMap: InputMap  #29 (line in Coconut source)
        configPreferredColorMode: Maybe[ColorMode]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configDebugLog, configInputMap, configPreferredColorMode,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls,  #29 (line in Coconut source)
        configDebugLog: Maybe[str]=nothing,  #30 (line in Coconut source)
        configInputMap: InputMap=(),  #31 (line in Coconut source)
        configPreferredColorMode: Maybe[ColorMode]=nothing):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (configDebugLog, configInputMap, configPreferredColorMode))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #29 (line in Coconut source)
        _field_defaults = {"configDebugLog": __new__.__defaults__[0], "configInputMap": __new__.__defaults__[1], "configPreferredColorMode": __new__.__defaults__[2]}  #29 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    def __mempty__() -> VtyUserConfig:  #41 (line in Coconut source)
        return VtyUserConfig()  #41 (line in Coconut source)


    def __mappend__(self, other: VtyUserConfig) -> VtyUserConfig:  #43 (line in Coconut source)
        return VtyUserConfig(  #43 (line in Coconut source)
            other.configDebugLog.__alt__(self.configDebugLog),  #44 (line in Coconut source)
            (*self.configInputMap, *other.configInputMap),  #45 (line in Coconut source)
            other.configPreferredColorMode.__alt__(self.configPreferredColorMode))  #46 (line in Coconut source)


    #: defaultConfig :: VtyUserConfig

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configDebugLog', 'configInputMap', 'configPreferredColorMode'))  #43 (line in Coconut source)

defaultConfig = VtyUserConfig()  #51 (line in Coconut source)

#: vtyDataDirectory :: IO FilePath
vtyDataDirectory: IO[str] = getAppUserDataDirectory("vty")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: vtyConfigPath :: IO FilePath
vtyConfigPath: IO[str] = vtyDataDirectory.__fmap__(_coconut_complex_partial(_os.path.join, {1: "config"}, 2, ()))  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

#: vtyConfigFileEnvName :: String
vtyConfigFileEnvName = "VTY_CONFIG_FILE"  #60 (line in Coconut source)

#: currentTerminalName :: IO (Maybe String)
currentTerminalName: IO[Maybe[str]] = lookupEnv("TERM")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)

#: overrideEnvConfig :: IO VtyUserConfig -- what the environment says: VTY_DEBUG_LOG is a file
overrideEnvConfig: IO[VtyUserConfig] = lookupEnv("VTY_DEBUG_LOG").__fmap__(  #66 (line in Coconut source)
    lambda path: VtyUserConfig(configDebugLog=path))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


def _words(s: str) -> T.List[T.Any]:  #71 (line in Coconut source)
    """Every value in a line, up to anything that isn't one."""  #72 (line in Coconut source)
    _coconut_case_match_to_0 = reads(s)  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #74 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #74 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #74 (line in Coconut source)
        value = _coconut.unmatched  #74 (line in Coconut source)
        rest = _coconut.unmatched  #74 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #74 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #74 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #74 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[0]  #74 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0:  #74 (line in Coconut source)
        value = _coconut_match_set_name_value  #74 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #74 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #74 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(value, rest)] + _\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return [value,] + _words(rest)  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        return []  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #71 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def _directive(name: str, rest: str) -> VtyUserConfig:  #80 (line in Coconut source)

        if name == "map":  #82 (line in Coconut source)
            first, after = lex(rest)[0] if lex(rest) else ("", "")  #83 (line in Coconut source)
            _coconut_case_match_to_1 = [nothing, *_words(after)] if first == "_" else _words(rest)  #84 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #85 (line in Coconut source)
                _coconut_match_set_name_term = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_modifiers = _coconut.unmatched  #85 (line in Coconut source)
                term = _coconut.unmatched  #86 (line in Coconut source)
                sent = _coconut.unmatched  #87 (line in Coconut source)
                key = _coconut.unmatched  #88 (line in Coconut source)
                modifiers = _coconut.unmatched  #89 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 4):  #85 (line in Coconut source)
                _coconut_match_set_name_term = _coconut_case_match_to_1[0]  #85 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_case_match_to_1[1], str):  #85 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_case_match_to_1[1]  #85 (line in Coconut source)
                    if (isinstance)(_coconut_case_match_to_1[2], Key):  #85 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_case_match_to_1[2]  #85 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_case_match_to_1[3], (list, tuple)):  #85 (line in Coconut source)
                            _coconut_match_set_name_modifiers = _coconut_case_match_to_1[3]  #85 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_1:  #85 (line in Coconut source)
                term = _coconut_match_set_name_term  #85 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #85 (line in Coconut source)
                key = _coconut_match_set_name_key  #85 (line in Coconut source)
                modifiers = _coconut_match_set_name_modifiers  #85 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #85 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [term, sent `isinstance` str, key `isinstance` Key, modifiers `isinstance` (list, tuple)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #85 (line in Coconut source)
                return VtyUserConfig(configInputMap=((  #91 (line in Coconut source)
                    Just(term) if (_coconut.isinstance)(term, str) else nothing,  #92 (line in Coconut source)
                    sent.encode("latin-1", "ignore"),  #93 (line in Coconut source)
                    EvKey(key, tuple(modifiers))),))  #94 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
                return defaultConfig  #97 (line in Coconut source)

            return None  #82 (line in Coconut source)
        if name == "debugLog":  #98 (line in Coconut source)
            return VtyUserConfig(  #98 (line in Coconut source)
                configDebugLog=next(  #99 (line in Coconut source)
                    (Just(path) for path in _words(rest)[:1] if (_coconut.isinstance)(path, str)), nothing))  #100 (line in Coconut source)
        if name == "colorMode":  #107 (line in Coconut source)
            return VtyUserConfig(configPreferredColorMode=next((  #103 (line in Coconut source)
                    mode  #105 (line in Coconut source)
                    for name in _words(rest)[:1]  #106 (line in Coconut source)
                    if (_coconut.isinstance)(name, str)  #107 (line in Coconut source)
                    for mode in [readMaybe(name, ColorMode),]  #108 (line in Coconut source)
                    if isJust(mode)),  #109 (line in Coconut source)
                nothing))  #111 (line in Coconut source)
        return defaultConfig  #113 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_match_params('1 name, rest', {"name": 'str', "rest": 'str', "return": 'VtyUserConfig'})  #80 (line in Coconut source)
    def _directive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                if _coconut_match_args[0] == "map":  #82 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #82 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #82 (line in Coconut source)

                first, after = lex(rest)[0] if lex(rest) else ("", "")  #83 (line in Coconut source)
                _coconut_case_match_to_1 = [nothing, *_words(after)] if first == "_" else _words(rest)  #84 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #85 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut.unmatched  #85 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut.unmatched  #85 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut.unmatched  #85 (line in Coconut source)
                    _coconut_match_set_name_modifiers = _coconut.unmatched  #85 (line in Coconut source)
                    term = _coconut.unmatched  #86 (line in Coconut source)
                    sent = _coconut.unmatched  #87 (line in Coconut source)
                    key = _coconut.unmatched  #88 (line in Coconut source)
                    modifiers = _coconut.unmatched  #89 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 4):  #85 (line in Coconut source)
                    _coconut_match_set_name_term = _coconut_case_match_to_1[0]  #85 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_case_match_to_1[1], str):  #85 (line in Coconut source)
                        _coconut_match_set_name_sent = _coconut_case_match_to_1[1]  #85 (line in Coconut source)
                        if (isinstance)(_coconut_case_match_to_1[2], Key):  #85 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_case_match_to_1[2]  #85 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_case_match_to_1[3], (list, tuple)):  #85 (line in Coconut source)
                                _coconut_match_set_name_modifiers = _coconut_case_match_to_1[3]  #85 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #85 (line in Coconut source)
                if _coconut_case_match_check_1:  #85 (line in Coconut source)
                    term = _coconut_match_set_name_term  #85 (line in Coconut source)
                    sent = _coconut_match_set_name_sent  #85 (line in Coconut source)
                    key = _coconut_match_set_name_key  #85 (line in Coconut source)
                    modifiers = _coconut_match_set_name_modifiers  #85 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #85 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [term, sent `isinstance` str, key `isinstance` Key, modifiers `isinstance` (list, tuple)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #85 (line in Coconut source)
                    return VtyUserConfig(configInputMap=((  #91 (line in Coconut source)
                        Just(term) if (_coconut.isinstance)(term, str) else nothing,  #92 (line in Coconut source)
                        sent.encode("latin-1", "ignore"),  #93 (line in Coconut source)
                        EvKey(key, tuple(modifiers))),))  #94 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
                    return defaultConfig  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                if _coconut_match_args[0] == "debugLog":  #98 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #98 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #98 (line in Coconut source)

                return VtyUserConfig(  #98 (line in Coconut source)
                    configDebugLog=next(  #99 (line in Coconut source)
                        (Just(path) for path in _words(rest)[:1] if (_coconut.isinstance)(path, str)), nothing))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                if _coconut_match_args[0] == "colorMode":  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #103 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_3  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #103 (line in Coconut source)

                return VtyUserConfig(configPreferredColorMode=next((  #103 (line in Coconut source)
                        mode  #105 (line in Coconut source)
                        for name in _words(rest)[:1]  #106 (line in Coconut source)
                        if (_coconut.isinstance)(name, str)  #107 (line in Coconut source)
                        for mode in [readMaybe(name, ColorMode),]  #108 (line in Coconut source)
                        if isJust(mode)),  #109 (line in Coconut source)
                    nothing))  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)

                return defaultConfig  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _directive', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def runParseConfig(name: str, content: bytes) -> VtyUserConfig:  #116 (line in Coconut source)
    """runParseConfig :: String -> ByteString -> VtyUserConfig -- lines that aren't understood are ignored"""  #117 (line in Coconut source)
    return (reduce)(VtyUserConfig.__mappend__, (map)(  #118 (line in Coconut source)
        lambda found: _directive(*found[0]),  #119 (line in Coconut source)
        (filter)(bool, (map)(lex, content.decode("utf-8", "replace").splitlines())))  #118 (line in Coconut source)
        , defaultConfig)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParseConfig)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def parseConfigFile(path: str) -> IO[VtyUserConfig]:  #123 (line in Coconut source)
    """parseConfigFile :: FilePath -> IO VtyUserConfig -- the defaults, if there's no such file"""  #124 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: runParseConfig(path, _content(path)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseConfigFile)  #123 (line in Coconut source)


def _content(path: str) -> bytes:  #128 (line in Coconut source)
    try:  #129 (line in Coconut source)
        with open(path, "rb") as file:  #130 (line in Coconut source)
            return file.read()  #131 (line in Coconut source)
    except OSError:  #132 (line in Coconut source)
        return b""  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #128 (line in Coconut source)


@do  #136 (line in Coconut source)
@_coconut_lazy_annotated  #137 (line in Coconut source)
async def _user_config() -> IO[VtyUserConfig]:  #137 (line in Coconut source)
    own = await parseConfigFile(await vtyConfigPath)  #138 (line in Coconut source)
    _coconut_match_result_0: VtyUserConfig  #139 (line in Coconut source)
    _coconut_case_match_to_2 = await lookupEnv(vtyConfigFileEnvName)  #139 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #140 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #140 (line in Coconut source)
        path = _coconut.unmatched  #140 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #140 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #140 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_4[0]  #140 (line in Coconut source)
            _coconut_case_match_check_2 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_2:  #140 (line in Coconut source)
        path = _coconut_match_set_name_path  #140 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #140 (line in Coconut source)
        _coconut_match_result_0 = await parseConfigFile(path)  #140 (line in Coconut source)
    else:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #141 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #141 (line in Coconut source)
                _coconut_case_match_check_2 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #141 (line in Coconut source)
            _coconut_match_result_0 = defaultConfig  #141 (line in Coconut source)
        else:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #139 (line in Coconut source)
                    _coconut.match_already_handled()  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #139 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #139 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #139 (line in Coconut source)
                raise _coconut_MatchError('named: VtyUserConfig = match await lookupEnv(vtyConfigFileEnvName):', _coconut_case_match_to_2)  #139 (line in Coconut source)

    named: VtyUserConfig = _coconut_match_result_0  #139 (line in Coconut source)

    return overrideEnvConfig.__fmap__(own.__mappend__(named).__mappend__)  #142 (line in Coconut source)


#: userConfig :: IO VtyUserConfig -- all of a user's settings

userConfig: IO[VtyUserConfig] = _user_config()  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "VtyUserConfig",  #150 (line in Coconut source)
    "defaultConfig",  #151 (line in Coconut source)
    "vtyDataDirectory",  #152 (line in Coconut source)
    "vtyConfigPath",  #153 (line in Coconut source)
    "vtyConfigFileEnvName",  #154 (line in Coconut source)
    "currentTerminalName",  #155 (line in Coconut source)
    "overrideEnvConfig",  #156 (line in Coconut source)
    "runParseConfig",  #157 (line in Coconut source)
    "parseConfigFile",  #158 (line in Coconut source)
    "userConfig",  #159 (line in Coconut source)
    "InputMap"]  #160 (line in Coconut source)
