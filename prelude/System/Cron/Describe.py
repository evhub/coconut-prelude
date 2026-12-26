#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26ec6dff

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/Cron/Describe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Describe (from the cron package): schedules in words.

    schedule = fromRight(None, parseCronSchedule("*/5 9-17 * * 1-5"))
    describe(defaultOpts, schedule) == (
        "Every 5 minutes, between 09:00 AM and 05:00 PM, Monday through Friday"
    )
    describe(twentyFourHourFormat <> verbose, schedule)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.Data.List.NonEmpty import toList  #13 (line in Coconut source)
from prelude.System.Cron.Types import BaseField  #14 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #14 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #14 (line in Coconut source)
from prelude.System.Cron.Types import Field  #14 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #14 (line in Coconut source)
from prelude.System.Cron.Types import RangeField  #14 (line in Coconut source)
from prelude.System.Cron.Types import SpecificField  #14 (line in Coconut source)
from prelude.System.Cron.Types import Star  #14 (line in Coconut source)
from prelude.System.Cron.Types import StepField  #14 (line in Coconut source)


# Options:

class _Options(_coconut.NamedTuple("_Options", [("twenty_four", 'bool'), ("verbose", 'bool')])):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('twenty_four', 'verbose')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        twenty_four: bool  #29 (line in Coconut source)
        verbose: bool  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (twenty_four, verbose,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, twenty_four: bool=False, verbose: bool=False):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (twenty_four, verbose))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #29 (line in Coconut source)
        _field_defaults = {"twenty_four": __new__.__defaults__[0], "verbose": __new__.__defaults__[1]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('twenty_four', 'verbose'))  #29 (line in Coconut source)


class OptionBuilder(_coconut.NamedTuple("OptionBuilder", [("build", '_coconut.typing.Callable[[_Options], _Options]')])):  #32 (line in Coconut source)
    """
    data OptionBuilder
    -- how to describe a schedule: a Monoid, in which later options win
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('build',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        build: _coconut.typing.Callable[[_Options], _Options]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: OptionBuilder) -> OptionBuilder:  #38 (line in Coconut source)
        return OptionBuilder(  #38 (line in Coconut source)
            _coconut_base_compose(self.build, (other.build, 0, False)))  #39 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __mempty__() -> OptionBuilder:  #43 (line in Coconut source)
        return defaultOpts  #43 (line in Coconut source)


    #: defaultOpts :: OptionBuilder
    #: -- twelveHourFormat and notVerbose

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build',))  #43 (line in Coconut source)

defaultOpts = OptionBuilder(const(_Options()))  #48 (line in Coconut source)

#: twentyFourHourFormat :: OptionBuilder
twentyFourHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=True)))  #51 (line in Coconut source)

#: twelveHourFormat :: OptionBuilder
twelveHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=False)))  #54 (line in Coconut source)

#: verbose :: OptionBuilder
#: -- says "every hour", "every day", and so on
verbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=True)))  #58 (line in Coconut source)

#: notVerbose :: OptionBuilder
notVerbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=False)))  #61 (line in Coconut source)


# What to say about each kind of field:


class _Kind(_coconut.NamedTuple("_Kind", [("singular", 'str'), ("plural", 'str'), ("shown", '_coconut.typing.Callable[[int], str]'), ("specific", '(_coconut.typing.Tuple[str, str])'), ("ranged", '(_coconut.typing.Tuple[str, str, str])'), ("several", '(_coconut.typing.Tuple[str, str])'), ("starting", '_coconut.typing.Callable[[int], str]')])):  #67 (line in Coconut source)
    """
    The words for a kind of field, with what goes before and after a value, or
    before, between, and after the ends of a range, or before and after a
    list; and what to say about where steps start, if anything.
    """  #80 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        singular: str  #67 (line in Coconut source)
        plural: str  #67 (line in Coconut source)
        shown: _coconut.typing.Callable[[int], str]  #67 (line in Coconut source)
        specific: (_coconut.typing.Tuple[str, str])  #67 (line in Coconut source)
        ranged: (_coconut.typing.Tuple[str, str, str])  #67 (line in Coconut source)
        several: (_coconut.typing.Tuple[str, str])  #67 (line in Coconut source)
        starting: _coconut.typing.Callable[[int], str]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (singular, plural, shown, specific, ranged, several, starting,) = _coconut.data_field_getters(7)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting'))  #67 (line in Coconut source)

class _coconut_union__Described(_coconut.union_base):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Concrete], _coconut.typing.Type[_Every]], ...]]'  #83 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Described]]'  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_union_variants = ('_Concrete', '_Every')  #83 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Described = _coconut.class_named(_coconut_py_str('_Described'))(_coconut_union__Described)  #83 (line in Coconut source)
class _Concrete(_coconut_union__Described, _coconut.NamedTuple("_Concrete", [("text", 'str')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('text',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        text: str  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #84 (line in Coconut source)
class _Every(_coconut_union__Described, _coconut.NamedTuple("_Every", [("text", 'str')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('text',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        text: str  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #85 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    _Described = _Concrete | _Every  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_union__Described.__union_variants__ = (_Concrete, _Every)  #83 (line in Coconut source)
    _coconut_union__Described.__union__ = _coconut_union__Described  #83 (line in Coconut source)
    _Described = _coconut_union__Described  #83 (line in Coconut source)

_MONTHS = (  #88 (line in Coconut source)
    "January",  #89 (line in Coconut source)
    "February",  #90 (line in Coconut source)
    "March",  #91 (line in Coconut source)
    "April",  #92 (line in Coconut source)
    "May",  #93 (line in Coconut source)
    "June",  #94 (line in Coconut source)
    "July",  #95 (line in Coconut source)
    "August",  #96 (line in Coconut source)
    "September",  #97 (line in Coconut source)
    "October",  #98 (line in Coconut source)
    "November",  #99 (line in Coconut source)
    "December")  #100 (line in Coconut source)
_WEEKDAYS = (  #102 (line in Coconut source)
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")  #103 (line in Coconut source)

_month: _coconut.typing.Callable[[int], str] = lambda n: _MONTHS[min(max(n, 1), 12) - 1]  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
_weekday: _coconut.typing.Callable[[int], str] = lambda n: _WEEKDAYS[0 if n == 7 else min(max(n, 0), 6)]  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

_minutes = _Kind(  #109 (line in Coconut source)
    "minute",  #110 (line in Coconut source)
    "minutes",  #111 (line in Coconut source)
    str,  #112 (line in Coconut source)
    ("at", "minutes past the hour"),  #113 (line in Coconut source)
    ("minutes", "through", "past the hour"),  #114 (line in Coconut source)
    ("at", ""),  #115 (line in Coconut source)
    lambda n: f"starting at {n} minutes past the hour" if n else "")  #116 (line in Coconut source)
_days = _Kind(  #118 (line in Coconut source)
    "day",  #119 (line in Coconut source)
    "days",  #120 (line in Coconut source)
    str,  #121 (line in Coconut source)
    ("on day", "of the month"),  #122 (line in Coconut source)
    ("between days", "and", "of the month"),  #123 (line in Coconut source)
    ("on days", "of the month"), lambda n: f"starting on day {n} of the month")  #124 (line in Coconut source)
_months = _Kind(  #126 (line in Coconut source)
    "month", "months", _month, ("only in", ""), ("", "through", ""), ("only in", ""),  #127 (line in Coconut source)
    lambda n: f"{_month(n)} through December" if n != 1 else "")  #128 (line in Coconut source)
_weekdays = _Kind(  #130 (line in Coconut source)
    "day of the week",  #131 (line in Coconut source)
    "days of the week",  #132 (line in Coconut source)
    _weekday,  #133 (line in Coconut source)
    ("only on", ""),  #134 (line in Coconut source)
    ("", "through", ""),  #135 (line in Coconut source)
    ("only on", ""),  #136 (line in Coconut source)
    lambda n: f"{_weekday(n)} through Saturday")  #137 (line in Coconut source)


def _at(twenty_four: bool, minute: int, hour: int) -> str:  #141 (line in Coconut source)
    _coconut_where_half_0 = "AM" if hour < 12 else "PM"  #147 (line in Coconut source)


    return (  #142 (line in Coconut source)
        f"{hour:02}:{minute:02}"  #143 (line in Coconut source)
        if twenty_four  #144 (line in Coconut source)
        else f"{hour % 12 if hour > 12 else hour:02}:{minute:02} {_coconut_where_half_0}")  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #141 (line in Coconut source)


def _hours(twenty_four: bool) -> _Kind:  #150 (line in Coconut source)
    _coconut_where_shown_0 = _coconut_partial(_at, twenty_four, 0)  #154 (line in Coconut source)


    # Putting them together:

    return _Kind(  #150 (line in Coconut source)
        "hour", "hours", _coconut_where_shown_0, ("at", ""), ("between", "and", ""), ("at", ""),  #151 (line in Coconut source)
        lambda n: f"starting at {_coconut_where_shown_0(n)}" if n else "")  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hours)  #150 (line in Coconut source)


def _words(*words: str) -> str:  #159 (line in Coconut source)
    return " ".join(filter(None, words))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #159 (line in Coconut source)


def _listed(xs: T.List[str]) -> str:  #162 (line in Coconut source)
    return (  #163 (line in Coconut source)
        " and ".join(xs)  #164 (line in Coconut source)
        if len(xs) < 3  #165 (line in Coconut source)
        else ", ".join(xs[:-2]) + ", " + " and ".join(xs[-2:]))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #162 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _item(kind: _Kind, field: BaseField) -> str:  #170 (line in Coconut source)
        """One of a list's fields."""  #170 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #170 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #170 (line in Coconut source)
                pass  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(field)  #170 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #173 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #173 (line in Coconut source)
            return "every " + kind.singular  #173 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #174 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(field))[0]  #174 (line in Coconut source)
            return kind.shown(n)  #174 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #175 (line in Coconut source)
            begin = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[0]  #175 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[1]  #175 (line in Coconut source)
            return f"{kind.shown(begin)} through {kind.shown(end)}"  #175 (line in Coconut source)


        raise _coconut.NotImplementedError  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #170 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """One of a list's fields."""  #170 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Star):  #173 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Star, 'Star', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #173 (line in Coconut source)

                return "every " + kind.singular  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SpecificField):  #174 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #174 (line in Coconut source)
                n = _coconut_match_set_name_n  #174 (line in Coconut source)

                return _coconut_tail_call_of(kind.shown)(n)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RangeField):  #175 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_begin = _coconut_match_temp_5[0]  #175 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[1]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #175 (line in Coconut source)
                begin = _coconut_match_set_name_begin  #175 (line in Coconut source)
                end = _coconut_match_set_name_end  #175 (line in Coconut source)

                return f"{kind.shown(begin)} through {kind.shown(end)}"  #175 (line in Coconut source)



        if _coconut_match_check_0 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def _describeField(kind: _Kind, field: T.Any) -> _Described:  #178 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #178 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField) or _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField) or _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #178 (line in Coconut source)
                pass  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(field)  #178 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_1):  #180 (line in Coconut source)
            return _Every("every " + kind.singular)  #180 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #181 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(field))[0]  #181 (line in Coconut source)
            _coconut_case_before_0, _coconut_case_after_0 = kind.specific  #182 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_0, kind.shown(n), _coconut_case_after_0))  #183 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #184 (line in Coconut source)
            begin = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[0]  #184 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[1]  #184 (line in Coconut source)
            _coconut_case_before_1, between, _coconut_case_after_1 = kind.ranged  #185 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_1, kind.shown(begin), between, kind.shown(end), _coconut_case_after_1))  #186 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #187 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #187 (line in Coconut source)
            return _describeField(kind, _coconut_case_f_0)  #187 (line in Coconut source)
        _coconut_case_item_0 = field  #188 (line in Coconut source)
        if _coconut.bool():  #188 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ListField)  #188 (line in Coconut source)
            _coconut_case_fs_0 = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(_coconut_case_item_0))[0]  #188 (line in Coconut source)
            if Star() in toList(_coconut_case_fs_0):  #188 (line in Coconut source)
                return _describeField(kind, Star())  #188 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #189 (line in Coconut source)
            _coconut_case_fs_1 = _coconut_sentinel  #189 (line in Coconut source)
            _coconut_case_before_2, _coconut_case_after_2 = kind.several  #190 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_2, _listed([_item(kind, f) for f in toList(_coconut_case_fs_1)]), _coconut_case_after_2))  #191 (line in Coconut source)
        if _coconut.isinstance(field, StepField):  #192 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #192 (line in Coconut source)
            step = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[1]  #192 (line in Coconut source)
            return _Concrete(", ".join(filter(None, (  #192 (line in Coconut source)
                f"every {step} {kind.plural}",  #193 (line in Coconut source)
                _start(kind, _coconut_case_f_1)))))  #194 (line in Coconut source)


        raise _coconut.NotImplementedError  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'T.Any', "return": '_Described'})  #178 (line in Coconut source)
    def _describeField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #178 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #178 (line in Coconut source)
        while True:  #178 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            if not _coconut_match_check_1:  #180 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #180 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Star):  #180 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Star, 'Star', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_1 = True  #180 (line in Coconut source)
                if _coconut_match_check_1:  #180 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #180 (line in Coconut source)

                    return _Every("every " + kind.singular)  #180 (line in Coconut source)

            if not _coconut_match_check_1:  #181 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #181 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, SpecificField):  #181 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_9[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_1 = True  #181 (line in Coconut source)
                if _coconut_match_check_1:  #181 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #181 (line in Coconut source)
                    n = _coconut_match_set_name_n  #181 (line in Coconut source)

                    before, after = kind.specific  #182 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(n), after))  #183 (line in Coconut source)

            if not _coconut_match_check_1:  #184 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #184 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #184 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, RangeField):  #184 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #184 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_11[0]  #184 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_11[1]  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_1 = True  #184 (line in Coconut source)
                if _coconut_match_check_1:  #184 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #184 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #184 (line in Coconut source)
                    end = _coconut_match_set_name_end  #184 (line in Coconut source)

                    before, between, after = kind.ranged  #185 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(begin), between, kind.shown(end), after))  #186 (line in Coconut source)

            if not _coconut_match_check_1:  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #187 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Field):  #187 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Field, 'Field', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_13[0]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #187 (line in Coconut source)
                    f = _coconut_match_set_name_f  #187 (line in Coconut source)

                    try:  #187 (line in Coconut source)
                        _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #187 (line in Coconut source)
                    except _coconut.NameError:  #187 (line in Coconut source)
                        _coconut_tre_check_0 = False  #187 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #187 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, f)  #187 (line in Coconut source)
                        continue  #187 (line in Coconut source)
                    else:  #187 (line in Coconut source)
                        return _coconut_tail_call_of(_describeField)(kind, f)  #187 (line in Coconut source)


            if not _coconut_match_check_1:  #188 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #188 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ListField):  #188 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_1 = True  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #188 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #188 (line in Coconut source)
                    if Star() in toList(fs):  #188 (line in Coconut source)

                        try:  #188 (line in Coconut source)
                            _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #188 (line in Coconut source)
                        except _coconut.NameError:  #188 (line in Coconut source)
                            _coconut_tre_check_0 = False  #188 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #188 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, Star())  #188 (line in Coconut source)
                            continue  #188 (line in Coconut source)
                        else:  #188 (line in Coconut source)
                            return _coconut_tail_call_of(_describeField)(kind, Star())  #188 (line in Coconut source)

                    else:  #188 (line in Coconut source)
                        _coconut_match_check_1 = False  #188 (line in Coconut source)

            if not _coconut_match_check_1:  #189 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #189 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ListField):  #189 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #189 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_17[0]  #189 (line in Coconut source)
                            if not _coconut_match_kwargs:  #189 (line in Coconut source)
                                _coconut_match_check_1 = True  #189 (line in Coconut source)
                if _coconut_match_check_1:  #189 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #189 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #189 (line in Coconut source)

                    before, after = kind.several  #190 (line in Coconut source)
                    return _Concrete(_words(before, _listed([_item(kind, f) for f in toList(fs)]), after))  #191 (line in Coconut source)

            if not _coconut_match_check_1:  #192 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #192 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #192 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, StepField):  #192 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #192 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_19[0]  #192 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_19[1]  #192 (line in Coconut source)
                            if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                _coconut_match_check_1 = True  #192 (line in Coconut source)
                if _coconut_match_check_1:  #192 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #192 (line in Coconut source)
                    f = _coconut_match_set_name_f  #192 (line in Coconut source)
                    step = _coconut_match_set_name_step  #192 (line in Coconut source)

                    return _Concrete(", ".join(filter(None, (  #192 (line in Coconut source)
                        f"every {step} {kind.plural}",  #193 (line in Coconut source)
                        _start(kind, f)))))  #194 (line in Coconut source)



            if _coconut_match_check_1 is False:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _describeField', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
            return None  #178 (line in Coconut source)

    _coconut_recursive_func_0 = _describeField  #178 (line in Coconut source)



if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _start(kind: _Kind, field: BaseField) -> str:  #198 (line in Coconut source)
        """Where a step field's steps are."""  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(field)  #198 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_2):  #201 (line in Coconut source)
            return ""  #201 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #202 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(field))[0]  #202 (line in Coconut source)
            return kind.starting(n)  #202 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #203 (line in Coconut source)
            f = field  #203 (line in Coconut source)
            return _describeField(kind, f).text  #203 (line in Coconut source)


        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #198 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """Where a step field's steps are."""  #198 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if _coconut_match_args_len == 2:  #201 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Star):  #201 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Star, 'Star', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)

                return ""  #201 (line in Coconut source)

        if not _coconut_match_check_2:  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, SpecificField):  #202 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_23[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_2 = True  #202 (line in Coconut source)
            if _coconut_match_check_2:  #202 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #202 (line in Coconut source)
                n = _coconut_match_set_name_n  #202 (line in Coconut source)

                return _coconut_tail_call_of(kind.starting)(n)  #202 (line in Coconut source)

        if not _coconut_match_check_2:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #203 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, RangeField):  #203 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_24  #203 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_25  #203 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #203 (line in Coconut source)
                f = _coconut_match_set_name_f  #203 (line in Coconut source)

                return _describeField(kind, f).text  #203 (line in Coconut source)



        if _coconut_match_check_2 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    def _describeTime(twenty_four: bool, minute: CronField, hour: CronField) -> T.List[_Described]:  #206 (line in Coconut source)
        """What to say about the minutes and hours together."""  #206 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #209 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(minute))[0]  #209 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SpecificField)  #209 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(hour))[0]  #209 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, SpecificField)  #209 (line in Coconut source)
            _coconut_case_m_0 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(_coconut_case_item_1))[0]  #209 (line in Coconut source)
            _coconut_case_h_0 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(_coconut_case_item_2))[0]  #209 (line in Coconut source)
            return [_Concrete("at " + _at(twenty_four, _coconut_case_m_0, _coconut_case_h_0)),]  #210 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(minute))[0]  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RangeField)  #211 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(hour))[0]  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, SpecificField)  #211 (line in Coconut source)
            begin = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(_coconut_case_item_3))[0]  #211 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(_coconut_case_item_3))[1]  #211 (line in Coconut source)
            _coconut_case_h_1 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(_coconut_case_item_4))[0]  #211 (line in Coconut source)
            return [  #212 (line in Coconut source)
                _Concrete(  #213 (line in Coconut source)
                    f"every minute between {_at(twenty_four, begin, _coconut_case_h_1)} and {_at(twenty_four, end, _coconut_case_h_1)}"),]  #214 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour,  #219 (line in Coconut source)
            ListField) and _coconut.bool():  #220 (line in Coconut source)
            hs = _coconut_sentinel  #217 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(minute))[0]  #219 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, SpecificField)  #219 (line in Coconut source)
            _coconut_case_m_1 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(_coconut_case_item_5))[0]  #219 (line in Coconut source)
            if Star() not in toList(hs):  #220 (line in Coconut source)
                return [_Concrete("at " + _listed([_hourAt(twenty_four, _coconut_case_m_1, h) for h in toList(hs)])),]  #222 (line in Coconut source)
        return [  #223 (line in Coconut source)
            _Concrete(_describeField(_minutes, minute).text),  #224 (line in Coconut source)
            _describeField(_hours(twenty_four), hour)]  #225 (line in Coconut source)


else:  #206 (line in Coconut source)
    @_coconut_match_params('0 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'CronField', "hour": 'CronField', "return": 'T.List[_Described]'})  #206 (line in Coconut source)
    def _describeTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """What to say about the minutes and hours together."""  #206 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_3:  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #209 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #209 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, Field)) and (_coconut.isinstance(_coconut_match_temp_28, Field)):  #209 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Field, 'Field', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Field, 'Field', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #209 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[0]  #209 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30[0]  #209 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_31, SpecificField)) and (_coconut.isinstance(_coconut_match_temp_32, SpecificField)):  #209 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                            if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #209 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_33[0]  #209 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_34[0]  #209 (line in Coconut source)
                                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                                    _coconut_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_match_check_3:  #209 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #209 (line in Coconut source)
                m = _coconut_match_set_name_m  #209 (line in Coconut source)
                h = _coconut_match_set_name_h  #209 (line in Coconut source)

                return [_Concrete("at " + _at(twenty_four, m, h)),]  #210 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            if not TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Field)) if _coconut_match_args_len == 3 else False  #211 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #211 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #211 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #211 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #211 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_35, Field)) and (_coconut.isinstance(_coconut_match_temp_36, Field)):  #211 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Field, 'Field', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Field, 'Field', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #211 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_37[0]  #211 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_38[0]  #211 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_39, RangeField)) and (_coconut.isinstance(_coconut_match_temp_40, SpecificField)):  #211 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                                if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #211 (line in Coconut source)
                                    _coconut_match_set_name_begin = _coconut_match_temp_41[0]  #211 (line in Coconut source)
                                    _coconut_match_set_name_end = _coconut_match_temp_41[1]  #211 (line in Coconut source)
                                    _coconut_match_set_name_h = _coconut_match_temp_42[0]  #211 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                        _coconut_match_check_3 = True  #211 (line in Coconut source)
                if _coconut_match_check_3:  #211 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #211 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #211 (line in Coconut source)
                    end = _coconut_match_set_name_end  #211 (line in Coconut source)
                    h = _coconut_match_set_name_h  #211 (line in Coconut source)

                    return [_Concrete(  #213 (line in Coconut source)
                            f"every minute between {_at(twenty_four, begin, h)} and {_at(twenty_four, end, h)}"),]  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #217 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #217 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #217 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #217 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #217 (line in Coconut source)
                    if (  #217 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_43,  #218 (line in Coconut source)
                        Field)) and (_coconut.isinstance(_coconut_match_temp_44, ListField)):  #219 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Field, 'Field', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #217 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_45[0]  #217 (line in Coconut source)
                            _coconut_match_set_name_hs = _coconut_match_temp_46[0]  #217 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_47, SpecificField):  #217 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                                if _coconut_match_temp_48 is not None:  #217 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_48[0]  #217 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                        _coconut_match_check_3 = True  #217 (line in Coconut source)
                if _coconut_match_check_3:  #217 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #217 (line in Coconut source)
                    m = _coconut_match_set_name_m  #217 (line in Coconut source)
                    hs = _coconut_match_set_name_hs  #217 (line in Coconut source)
                    if Star() not in toList(hs):  #220 (line in Coconut source)

                        return [_Concrete("at " + _listed([_hourAt(twenty_four, m, h) for h in toList(hs)])),]  #222 (line in Coconut source)
                    else:  #220 (line in Coconut source)
                        _coconut_match_check_3 = False  #217 (line in Coconut source)

        if not _coconut_match_check_3:  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hour" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #223 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #223 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hour")  #223 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_49  #223 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_50  #223 (line in Coconut source)
                _coconut_match_set_name_hour = _coconut_match_temp_51  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #223 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #223 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #223 (line in Coconut source)

                return [_Concrete(_describeField(_minutes, minute).text),  #224 (line in Coconut source)
                    _describeField(_hours(twenty_four), hour)]  #225 (line in Coconut source)



        if _coconut_match_check_3 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _describeTime', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def _hourAt(twenty_four: bool, minute: int, hour: BaseField) -> str:  #229 (line in Coconut source)
        """One of a list of hours, with a minute."""  #229 (line in Coconut source)

        _coconut_case_fields_21 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        if _coconut.isinstance(hour, SpecificField):  #232 (line in Coconut source)
            h = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(hour))[0]  #232 (line in Coconut source)
            return _at(twenty_four, minute, h)  #232 (line in Coconut source)
        hours = hour  #233 (line in Coconut source)
        return _words(  #233 (line in Coconut source)
            _describeField(_minutes, SpecificField(minute)).text,  #234 (line in Coconut source)
            _describeField(_hours(twenty_four), hours).text)  #235 (line in Coconut source)


else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('3 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'int', "hour": 'BaseField', "return": 'str'})  #229 (line in Coconut source)
    def _hourAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
        """One of a list of hours, with a minute."""  #229 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        if not _coconut_match_check_4:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs) and ("minute" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, SpecificField):  #232 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_53[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_4 = True  #232 (line in Coconut source)
            if _coconut_match_check_4:  #232 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #232 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #232 (line in Coconut source)
                h = _coconut_match_set_name_h  #232 (line in Coconut source)

                return _coconut_tail_call_of(_at)(twenty_four, minute, h)  #232 (line in Coconut source)

        if not _coconut_match_check_4:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hours" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #233 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #233 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hours")  #233 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_54  #233 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_55  #233 (line in Coconut source)
                _coconut_match_set_name_hours = _coconut_match_temp_56  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_4 = True  #233 (line in Coconut source)
            if _coconut_match_check_4:  #233 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #233 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #233 (line in Coconut source)
                hours = _coconut_match_set_name_hours  #233 (line in Coconut source)

                return _coconut_tail_call_of(_words)(  #233 (line in Coconut source)
                    _describeField(_minutes, SpecificField(minute)).text,  #234 (line in Coconut source)
                    _describeField(_hours(twenty_four), hours).text)  #235 (line in Coconut source)



        if _coconut_match_check_4 is False:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hourAt', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)




def describe(options: OptionBuilder, schedule: CronSchedule) -> str:  #239 (line in Coconut source)
    """
    describe :: OptionBuilder -> CronSchedule -> String
    """  #242 (line in Coconut source)
    chosen = options.build(_Options())  #243 (line in Coconut source)
    always = [  #244 (line in Coconut source)
        *_describeTime(  #245 (line in Coconut source)
            chosen.twenty_four, schedule.minute.minuteSpec, schedule.hour.hourSpec),  #246 (line in Coconut source)
        _describeField(_days, schedule.dayOfMonth.dayOfMonthSpec),  #248 (line in Coconut source)
        _describeField(_weekdays, schedule.dayOfWeek.dayOfWeekSpec)]  #249 (line in Coconut source)
    month = _describeField(_months, schedule.month.monthSpec)  #251 (line in Coconut source)
    said = [  #252 (line in Coconut source)
        *(x.text for x in always if chosen.verbose or (isinstance)(x, _Concrete)),  #253 (line in Coconut source)
        *(x.text for x in [month,] if (isinstance)(x, _Concrete))]  #254 (line in Coconut source)
    text = ", ".join(said)  #256 (line in Coconut source)
    return text[:1].upper() + text[1:]  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #239 (line in Coconut source)


__all__ = [  #260 (line in Coconut source)
    "OptionBuilder",  #261 (line in Coconut source)
    "defaultOpts",  #262 (line in Coconut source)
    "twentyFourHourFormat",  #263 (line in Coconut source)
    "twelveHourFormat",  #264 (line in Coconut source)
    "verbose",  #265 (line in Coconut source)
    "notVerbose",  #266 (line in Coconut source)
    "describe"]  #267 (line in Coconut source)
