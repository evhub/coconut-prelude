#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f63895f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/Help.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit.Help (from the cmdargs package): the help
message of a mode.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Bounded  #8 (line in Coconut source)
from prelude.base.deriving import Enum  #8 (line in Coconut source)
from prelude.base.deriving import Eq  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import completeBash  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import completeZsh  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagNone  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOpt  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOptRare  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagReq  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Group  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeFlags  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeModes  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import Cols  #22 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import Line  #22 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import Text  #22 (line in Coconut source)


@deriving(Eq, Ord, Enum, Bounded, Read)  #25 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('HelpFormat'))  #26 (line in Coconut source)
class _coconut_union_HelpFormat(_coconut.union_base):  #26 (line in Coconut source)
    """
    data HelpFormat
        = HelpFormatDefault -- all of the modes, if there isn't too much to say
        | HelpFormatOne     -- only the first mode
        | HelpFormatAll     -- all of the modes
        | HelpFormatBash    -- a script for bash's completion
        | HelpFormatZsh     -- and for zsh's
    """  #34 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HelpFormatDefault], _coconut.typing.Type[HelpFormatOne], _coconut.typing.Type[HelpFormatAll], _coconut.typing.Type[HelpFormatBash], _coconut.typing.Type[HelpFormatZsh]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HelpFormat]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('HelpFormatDefault', 'HelpFormatOne', 'HelpFormatAll', 'HelpFormatBash', 'HelpFormatZsh')  #26 (line in Coconut source)
class HelpFormatDefault(_coconut_union_HelpFormat, _coconut.collections.namedtuple("HelpFormatDefault", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class HelpFormatOne(_coconut_union_HelpFormat, _coconut.collections.namedtuple("HelpFormatOne", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class HelpFormatAll(_coconut_union_HelpFormat, _coconut.collections.namedtuple("HelpFormatAll", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class HelpFormatBash(_coconut_union_HelpFormat, _coconut.collections.namedtuple("HelpFormatBash", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class HelpFormatZsh(_coconut_union_HelpFormat, _coconut.collections.namedtuple("HelpFormatZsh", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    HelpFormat: _coconut.typing.TypeAlias = HelpFormatDefault | HelpFormatOne | HelpFormatAll | HelpFormatBash | HelpFormatZsh  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_HelpFormat.__union_variants__ = (HelpFormatDefault, HelpFormatOne, HelpFormatAll, HelpFormatBash, HelpFormatZsh)  #26 (line in Coconut source)
    _coconut_union_HelpFormat.__union__ = _coconut_union_HelpFormat  #26 (line in Coconut source)
    HelpFormat = _coconut_union_HelpFormat  #26 (line in Coconut source)

def helpText(before: _coconut.typing.Sequence[str], shape: HelpFormat, mode: Mode[T.Any]) -> _coconut.typing.Sequence[Text]:  #43 (line in Coconut source)
    """
    helpText :: [String] -> HelpFormat -> Mode a -> [Text]
    -- a mode's help message, after some lines
    """  #47 (line in Coconut source)
    _coconut_where_start_0 = [*map(Line, before), *([Line(""),] if before else [])]  #55 (line in Coconut source)
    _coconut_where_program_0 = [*mode.modeNames, "unknown"][0]  #56 (line in Coconut source)


    _coconut_case_match_to_0 = shape  #48 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #49 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatDefault):  #49 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, HelpFormatDefault, 'HelpFormatDefault', 0)  #49 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
            _coconut_case_match_check_0 = True  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
        return [*_coconut_where_start_0, *helpTextDefault(mode)]  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatOne):  #50 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, HelpFormatOne, 'HelpFormatOne', 0)  #50 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return [*_coconut_where_start_0, *_one(mode)]  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatAll):  #51 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, HelpFormatAll, 'HelpFormatAll', 0)  #51 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #51 (line in Coconut source)
                _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
            return [*_coconut_where_start_0, *_all(mode)]  #51 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatBash):  #52 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, HelpFormatBash, 'HelpFormatBash', 0)  #52 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #52 (line in Coconut source)
                _coconut_case_match_check_0 = True  #52 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            return [*map(Line, completeBash(_coconut_where_program_0)),]  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatZsh):  #53 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, HelpFormatZsh, 'HelpFormatZsh', 0)  #53 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #53 (line in Coconut source)
                _coconut_case_match_check_0 = True  #53 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
            return [*map(Line, completeZsh(_coconut_where_program_0)),]  #53 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HelpFormatDefault) or _coconut.isinstance(_coconut_case_match_to_0, HelpFormatOne) or _coconut.isinstance(_coconut_case_match_to_0, HelpFormatAll) or _coconut.isinstance(_coconut_case_match_to_0, HelpFormatBash) or _coconut.isinstance(_coconut_case_match_to_0, HelpFormatZsh):  #48 (line in Coconut source)
                _coconut.match_already_handled()  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #48 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #48 (line in Coconut source)

    raise _coconut_MatchError('match shape:', _coconut_case_match_to_0)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpText)  #43 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def helpTextDefault(mode: Mode[T.Any]) -> _coconut.typing.Sequence[Text]:  #59 (line in Coconut source)
    """What a mode shows, which is about all of the modes in it if they fit in 40 lines."""  #60 (line in Coconut source)
    _coconut_where_everything_0 = _all(mode)  #62 (line in Coconut source)


    if len(_coconut_where_everything_0) <= 40:  #61 (line in Coconut source)
        return _coconut_where_everything_0  #61 (line in Coconut source)
    return _coconut_tail_call_of(_one)(mode)  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpTextDefault)  #59 (line in Coconut source)


def _all(mode: Mode[T.Any]) -> _coconut.typing.Sequence[Text]:  #65 (line in Coconut source)
    _coconut_where_before_0, _coconut_where_after_0 = _parts(mode)  #79 (line in Coconut source)


    return [  #66 (line in Coconut source)
        *_coconut_where_before_0, *_coconut_where_after_0, *(  #68 (line in Coconut source)
            line  #70 (line in Coconut source)
            for inner in modeModes(mode)  #71 (line in Coconut source)
            for line in [Line(""), *_all(inner._replace(  #72 (line in Coconut source)
                modeNames=[  #73 (line in Coconut source)
                    " ".join([*mode.modeNames[:1], name]) for name in inner.modeNames]))])]  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #65 (line in Coconut source)


def _one(mode: Mode[T.Any]) -> _coconut.typing.Sequence[Text]:  #82 (line in Coconut source)
    _coconut_where_before_1, _coconut_where_after_1 = _parts(mode)  #84 (line in Coconut source)
    _coconut_where_inside_0 = mode.modeGroupModes  #85 (line in Coconut source)
    _coconut_where_commands_0 = [  #86 (line in Coconut source)
        *([Line("Commands:"),] if _coconut_where_inside_0.groupUnnamed else []),  #87 (line in Coconut source)
        *_group(lambda m: [_columns("".join(m.modeNames[:1]), " " + m.modeHelp),], _coconut_where_inside_0)]  #88 (line in Coconut source)


    return [*_coconut_where_before_1, *_spaced(_coconut_where_commands_0), *_coconut_where_after_1]  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #82 (line in Coconut source)


def _parts(mode: Mode[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Text], _coconut.typing.Sequence[Text]]):  #92 (line in Coconut source)
    """How to run a mode, and its flags."""  #93 (line in Coconut source)
    _coconut_where_inside_1, _coconut_where_flags_0 = mode.modeGroupModes, mode.modeGroupFlags  #112 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = mode.modeArgs  #113 (line in Coconut source)


    return ([  #94 (line in Coconut source)
            Line(" ".join([  #96 (line in Coconut source)
                *mode.modeNames[:1],  #97 (line in Coconut source)
                *(["[COMMAND] ...",] if _coconut_where_inside_1.groupUnnamed or _coconut_where_inside_1.groupNamed else []),  #98 (line in Coconut source)
                *(["[OPTIONS]",] if modeFlags(mode) else []),  #99 (line in Coconut source)
                *(arg.argType for arg in (*_coconut_where_first_0, *maybeToList(_coconut_where_rest_0)))])),  #100 (line in Coconut source)
            *([Line(f"  {mode.modeHelp}"),] if mode.modeHelp else [])], [  #102 (line in Coconut source)
            *_spaced([  #105 (line in Coconut source)
                *([Line("Flags:"),] if _coconut_where_flags_0.groupUnnamed and _coconut_where_flags_0.groupNamed else []),  #106 (line in Coconut source)
                *_group(helpFlag, _coconut_where_flags_0)]),  #107 (line in Coconut source)
            *_spaced([*map(Line, mode.modeHelpSuffix),])])  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #92 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)

def _group(shown: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Sequence[Text]], group: Group[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[Text]:  #116 (line in Coconut source)
    return [  #117 (line in Coconut source)
        *flatten(map(shown, group.groupUnnamed)), *(  #118 (line in Coconut source)
            line  #120 (line in Coconut source)
            for name, xs in group.groupNamed  #121 (line in Coconut source)
            for line in [Line(f"{name}:"), *flatten(map(shown, xs))])]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #116 (line in Coconut source)


def helpFlag(flag: Flag[T.Any]) -> _coconut.typing.Sequence[Text]:  #127 (line in Coconut source)
    """A flag's line."""  #128 (line in Coconut source)
    _coconut_where_short_0 = [name for name in flag.flagNames if len(name) == 1]  #134 (line in Coconut source)
    _coconut_where_long_0 = [name for name in flag.flagNames if len(name) != 1]  #135 (line in Coconut source)
    _coconut_where_kind_0 = flag.flagType or "ITEM"  #136 (line in Coconut source)
    _coconut_case_match_to_1 = flag.flagInfo  #137 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #138 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, FlagReq if TYPE_CHECKING or _coconut_type(FlagReq) is _coconut_type else _coconut_checkable(FlagReq)):  #138 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, FlagReq, 'FlagReq', 0)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #138 (line in Coconut source)
            _coconut_case_match_check_1 = True  #138 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            assert _coconut.isinstance(flag.flagInfo, FlagReq)  #138 (line in Coconut source)
        _coconut_where_value_0 = f"={_coconut_where_kind_0}"  #138 (line in Coconut source)
    else:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #139 (line in Coconut source)
            assert not _coconut.isinstance(flag.flagInfo, _coconut.unhandled_data_type(FlagReq, 0)[0] or FlagReq)  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FlagOpt if TYPE_CHECKING or _coconut_type(FlagOpt) is _coconut_type else _coconut_checkable(FlagOpt)):  #139 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, FlagOpt, 'FlagOpt', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #139 (line in Coconut source)
                _coconut_case_match_check_1 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                assert _coconut.isinstance(flag.flagInfo, FlagOpt)  #139 (line in Coconut source)
            _coconut_where_value_0 = f"[={_coconut_where_kind_0}]"  #139 (line in Coconut source)
        else:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #140 (line in Coconut source)
                assert not _coconut.isinstance(flag.flagInfo, _coconut.unhandled_data_type(FlagOpt, 1)[0] or FlagOpt)  #140 (line in Coconut source)
            _coconut_case_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_1:  #140 (line in Coconut source)
                _coconut_case_match_check_1 = False  #140 (line in Coconut source)
                if not _coconut_case_match_check_1:  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, FlagOptRare if TYPE_CHECKING or _coconut_type(FlagOptRare) is _coconut_type else _coconut_checkable(FlagOptRare)):  #140 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, FlagOptRare, 'FlagOptRare', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #140 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #140 (line in Coconut source)

                if not _coconut_case_match_check_1:  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, FlagNone if TYPE_CHECKING or _coconut_type(FlagNone) is _coconut_type else _coconut_checkable(FlagNone)):  #140 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, FlagNone, 'FlagNone', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #140 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #140 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    assert _coconut.isinstance(flag.flagInfo, (FlagOptRare, FlagNone))  #140 (line in Coconut source)
                _coconut_where_value_0 = ""  #140 (line in Coconut source)
            else:  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagReq, 0)[0] or FlagReq) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagOpt, 1)[0] or FlagOpt) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagOptRare, 1)[0] or FlagOptRare) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagNone, 0)[0] or FlagNone):  #137 (line in Coconut source)
                        _coconut.match_already_handled()  #137 (line in Coconut source)
                    else:  #137 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #137 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #137 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #137 (line in Coconut source)
                    raise _coconut_MatchError('value = match flag.flagInfo:', _coconut_case_match_to_1)  #137 (line in Coconut source)

    _coconut_where_valued_0 = lambda names: [names[0] + _coconut_where_value_0, *names[1:]] if names else []  #141 (line in Coconut source)


    return [_columns(  #129 (line in Coconut source)
        " ".join([f"-{_coconut_comp_name}" for _coconut_comp_name in (_coconut_where_short_0 if _coconut_where_long_0 else _coconut_where_valued_0(_coconut_where_short_0))]),  #130 (line in Coconut source)
        " ".join([f"--{_coconut_comp_name}" for _coconut_comp_name in _coconut_where_valued_0(_coconut_where_long_0)]),  #131 (line in Coconut source)
        " " + flag.flagHelp),]  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpFlag)  #127 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _columns(first: str, *rest: str) -> Text:  #144 (line in Coconut source)
    return _coconut_tail_call_of(Cols)([f"  {first}", *map((_coconut_left_section(_coconut.operator.add, " ")), rest)])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #144 (line in Coconut source)


def _spaced(text: _coconut.typing.Sequence[Text]) -> _coconut.typing.Sequence[Text]:  #147 (line in Coconut source)
    return [Line(""), *text] if text else []  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #147 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "HelpFormat",  #151 (line in Coconut source)
    "HelpFormatDefault",  #152 (line in Coconut source)
    "HelpFormatOne",  #153 (line in Coconut source)
    "HelpFormatAll",  #154 (line in Coconut source)
    "HelpFormatBash",  #155 (line in Coconut source)
    "HelpFormatZsh",  #156 (line in Coconut source)
    "helpText",  #157 (line in Coconut source)
    "helpTextDefault",  #158 (line in Coconut source)
    "helpFlag"]  #159 (line in Coconut source)
