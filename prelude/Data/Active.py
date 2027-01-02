#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77b04d22

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Active.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Active (the active package): values that change over time, for an era or
always.

    d = fmap(t => t * t, stretch(2, ui))
    simulate(2, d) == [0, 0.0625, 0.25, 0.5625, 1]
    movie([ui, backwards(ui), pure(3)])

Times and durations are plain numbers here.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from fractions import Fraction  #14 (line in Coconut source)

from prelude.base.classes import Mempty  #16 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'float')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'float', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Duration = _coconut.TypeAliasType("Duration", 'float')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Duration = _coconut_type_alias('Duration', 'float', _coconut.globals())  #22 (line in Coconut source)


#: toTime, fromTime, toDuration, fromDuration :: n -> n
#: -- which aren't newtypes here
toTime = ident  #26 (line in Coconut source)
fromTime = ident  #27 (line in Coconut source)
toDuration = ident  #28 (line in Coconut source)
fromDuration = ident  #29 (line in Coconut source)


class Era(_coconut.NamedTuple("Era", [("start", 'Time'), ("end", 'Time')])):  #32 (line in Coconut source)
    """
    newtype Era n = Era (Min (Time n), Max (Time n))
    -- <> is from the start of the first one to the end of the last
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('start', 'end')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        start: Time  #32 (line in Coconut source)
        end: Time  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: Era) -> Era:  #38 (line in Coconut source)
        return Era(  #38 (line in Coconut source)
            min(self.start, other.start), max(self.end, other.end))  #39 (line in Coconut source)


    #: mkEra :: Time n -> Time n -> Era n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #38 (line in Coconut source)

mkEra = Era  #44 (line in Coconut source)


def start(era: Era) -> Time:  #47 (line in Coconut source)
    """
    start :: Era n -> Time n
    """  #50 (line in Coconut source)
    return era.start  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #47 (line in Coconut source)


def end(era: Era) -> Time:  #54 (line in Coconut source)
    """
    end :: Era n -> Time n
    """  #57 (line in Coconut source)
    return era.end  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(end)  #54 (line in Coconut source)


def duration(era: Era) -> Duration:  #61 (line in Coconut source)
    """
    duration :: Num n => Era n -> Duration n
    """  #64 (line in Coconut source)
    return era.end - era.start  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duration)  #61 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.typing.Tuple['Era', '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __match_args__ = ('era', 'runDynamic')  #68 (line in Coconut source)
        def __new__(cls, era: 'Era', runDynamic: '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]'):  #68 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def era(self) -> 'Era':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def runDynamic(self) -> '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.NamedTuple("Dynamic", [("era", 'Era'), ("runDynamic", '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class Dynamic(_coconut_data_fields_Dynamic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
    """
    data Dynamic a = Dynamic { era :: Era Rational, runDynamic :: Time Rational -> a }
    -- also a value before and after its era, whatever that may be
    """  #72 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('era', 'runDynamic')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        era: Era  #68 (line in Coconut source)
        runDynamic: _coconut.typing.Callable[[Time], _coconut_typevar_A_0]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (era, runDynamic,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __fmap__(  #74 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Dynamic[_coconut_typevar_B_0]:  #75 (line in Coconut source)
        return Dynamic(  #74 (line in Coconut source)
            self.era, _coconut_forward_compose(self.runDynamic, func))  #75 (line in Coconut source)


    def __mappend__(self, other: Dynamic[T.Any]) -> Dynamic[T.Any]:  #78 (line in Coconut source)
        return Dynamic((_coconut_op_U3c_U3e)(self.era, other.era), lambda t: (_coconut_op_U3c_U3e)(self.runDynamic(t), other.runDynamic(t)))  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('era', 'runDynamic'))  #79 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

def mkDynamic(start: Time, end: Time, func: _coconut.typing.Callable[[Time], _coconut_typevar_A_1]) -> Dynamic[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """
    mkDynamic :: Time Rational -> Time Rational -> (Time Rational -> a) -> Dynamic a
    """  #85 (line in Coconut source)
    return Dynamic(Era(start, end), func)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDynamic)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def onDynamic(func: _coconut.typing.Callable[[Time, Time, _coconut.typing.Callable[[Time], _coconut_typevar_A_2]], _coconut_typevar_B_1], d: Dynamic[_coconut_typevar_A_2]) -> _coconut_typevar_B_1:  #89 (line in Coconut source)
    """
    onDynamic :: (Time Rational -> Time Rational -> (Time Rational -> a) -> b) -> Dynamic a -> b
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(func)(d.era.start, d.era.end, d.runDynamic)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onDynamic)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def shiftDynamic(by: Duration, d: Dynamic[_coconut_typevar_A_3]) -> Dynamic[_coconut_typevar_A_3]:  #96 (line in Coconut source)
    """
    shiftDynamic :: Duration Rational -> Dynamic a -> Dynamic a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(mkDynamic)(d.era.start + by, d.era.end + by, lambda t: d.runDynamic(t - by))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftDynamic)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Active: 'Active[_coconut.typing.Any]'  #103 (line in Coconut source)
class _coconut_union_Active(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_4]):  #103 (line in Coconut source)
    """
    newtype Active a
    -- always the same, or a Dynamic. An Applicative, and a Monoid if its
    --  values are one, which joins what's there at the same time.
    """  #108 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Active[_coconut.typing.Any]], ...]]'  #103 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Active[_coconut.typing.Any]]]'  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        _coconut_union_variants = ('_Constant', '_Changing')  #103 (line in Coconut source)

    if TYPE_CHECKING:  #112 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2]) -> Active[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
                if _coconut.isinstance(self, _Constant) or _coconut.isinstance(self, _Changing):  #112 (line in Coconut source)
                    pass  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #112 (line in Coconut source)
            if _coconut.isinstance(self, _Constant):  #114 (line in Coconut source)
                x = self.value  #114 (line in Coconut source)
                return _Constant(func(x))  #114 (line in Coconut source)
            if _coconut.isinstance(self, _Changing):  #115 (line in Coconut source)
                d = self.value  #115 (line in Coconut source)
                return _Changing(d.__fmap__(func))  #115 (line in Coconut source)

            raise _coconut.NotImplementedError  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #112 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #112 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #112 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _Constant):  #114 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Constant and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Constant, '_Constant', 1)  #114 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #114 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)
                    func = _coconut_match_set_name_func  #114 (line in Coconut source)

                    return _Constant(func(x))  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, _Changing):  #115 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Changing and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, _Changing, '_Changing', 1)  #115 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #115 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_5[0]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    d = _coconut_match_set_name_d  #115 (line in Coconut source)
                    func = _coconut_match_set_name_func  #115 (line in Coconut source)

                    return _Changing(d.__fmap__(func))  #115 (line in Coconut source)


            if _coconut_match_check_0 is False:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




    @staticmethod  #117 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> Active[_coconut_typevar_B_3]:  #118 (line in Coconut source)
        return _Constant(x)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], other: Active[T.Any]) -> Active[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
        return _coconut_tail_call_of(_together)(  #120 (line in Coconut source)
            lambda f, x: f(x), self, other)  #121 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], other: Active[T.Any]) -> Active[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
        return _coconut_tail_call_of(_together)(  #124 (line in Coconut source)
            (_coconut_op_U3c_U3e), self, other)  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Active = _coconut.class_named(_coconut_py_str('Active'))(_coconut_union_Active)  #103 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #109 (line in Coconut source)
        __match_args__ = ('value',)  #109 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_4'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_4':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.NamedTuple("_Constant", [("value", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class _Constant(_coconut_union_Active[_coconut_typevar_A_4], _coconut_data_fields__Constant[_coconut_typevar_A_4], _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('value',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        value: _coconut_typevar_A_4  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #109 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    class _coconut_data_fields__Changing(_coconut.typing.Tuple['Dynamic[_coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #110 (line in Coconut source)
        __match_args__ = ('value',)  #110 (line in Coconut source)
        def __new__(cls, value: 'Dynamic[_coconut_typevar_A_4]'):  #110 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def value(self) -> 'Dynamic[_coconut_typevar_A_4]':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    class _coconut_data_fields__Changing(_coconut.NamedTuple("_Changing", [("value", 'Dynamic[_coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #110 (line in Coconut source)
        __slots__ = ()  #110 (line in Coconut source)
class _Changing(_coconut_union_Active[_coconut_typevar_A_4], _coconut_data_fields__Changing[_coconut_typevar_A_4], _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('value',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        value: Dynamic[_coconut_typevar_A_4]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #110 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    Active: _coconut.typing.TypeAlias = _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]]  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _coconut_union_Active.__union_variants__ = (_Constant, _Changing)  #103 (line in Coconut source)
    _coconut_union_Active.__union__ = _coconut_union_Active  #103 (line in Coconut source)
    Active = _coconut_union_Active  #103 (line in Coconut source)

if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _together(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Active[T.Any], y: Active[T.Any]) -> Active[T.Any]:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(x, _Constant):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            elif _coconut.isinstance(x, _Changing):  #129 (line in Coconut source)
                _coconut.match_unhandled(x)  #129 (line in Coconut source)
                if _coconut.isinstance(y, _Constant) or _coconut.isinstance(y, _Changing):  #129 (line in Coconut source)
                    pass  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_unhandled(x)  #129 (line in Coconut source)
                if _coconut.isinstance(y, _Constant):  #129 (line in Coconut source)
                    pass  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #129 (line in Coconut source)
        if _coconut.isinstance(x, _Constant):  #135 (line in Coconut source)
            _coconut_case_x_0 = x.value  #135 (line in Coconut source)
            return y.__fmap__(_coconut_partial(func, _coconut_case_x_0))  #135 (line in Coconut source)
        if _coconut.isinstance(y, _Constant):  #136 (line in Coconut source)
            _coconut_case_y_0 = y.value  #136 (line in Coconut source)
            return x.__fmap__(_coconut_complex_partial(func, {1: _coconut_case_y_0}, 2, ()))  #136 (line in Coconut source)
        _coconut_case_item_0 = x  #137 (line in Coconut source)
        _coconut_case_item_1 = y  #137 (line in Coconut source)
        if _coconut.bool():  #137 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Changing)  #137 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Changing)  #137 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_0.value  #137 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_1.value  #137 (line in Coconut source)
            return _Changing(Dynamic((_coconut_op_U3c_U3e)(_coconut_case_x_1.era, _coconut_case_y_1.era), lambda t: func(_coconut_case_x_1.runDynamic(t), _coconut_case_y_1.runDynamic(t))))  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Active[T.Any]', "y": 'Active[T.Any]', "return": 'Active[T.Any]'})  #129 (line in Coconut source)
    def _together(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Constant):  #135 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Constant and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Constant, '_Constant', 1)  #135 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #135 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                func = _coconut_match_set_name_func  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)
                y = _coconut_match_set_name_y  #135 (line in Coconut source)

                return _coconut_tail_call_of(y.__fmap__)(_coconut_partial(func, x))  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #136 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Constant):  #136 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Constant and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Constant, '_Constant', 1)  #136 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)
                func = _coconut_match_set_name_func  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)
                y = _coconut_match_set_name_y  #136 (line in Coconut source)

                return _coconut_tail_call_of(x.__fmap__)(_coconut_complex_partial(func, {1: y}, 2, ()))  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #137 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #137 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, _Changing)) and (_coconut.isinstance(_coconut_match_temp_12, _Changing)):  #137 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Changing and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, _Changing, '_Changing', 1)  #137 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Changing and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Changing, '_Changing', 1)  #137 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_14[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                func = _coconut_match_set_name_func  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
                y = _coconut_match_set_name_y  #137 (line in Coconut source)

                return _Changing(Dynamic((_coconut_op_U3c_U3e)(x.era, y.era), lambda t: func(x.runDynamic(t), y.runDynamic(t))))  #138 (line in Coconut source)



        if _coconut_match_check_1 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _together', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #141 (line in Coconut source)

def fromDynamic(d: Dynamic[_coconut_typevar_A_5]) -> Active[_coconut_typevar_A_5]:  #141 (line in Coconut source)
    """
    fromDynamic :: Dynamic a -> Active a
    """  #144 (line in Coconut source)
    return _Changing(d)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDynamic)  #141 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #148 (line in Coconut source)

def mkActive(start: Time, end: Time, func: _coconut.typing.Callable[[Time], _coconut_typevar_A_6]) -> Active[_coconut_typevar_A_6]:  #148 (line in Coconut source)
    """
    mkActive :: Time Rational -> Time Rational -> (Time Rational -> a) -> Active a
    """  #151 (line in Coconut source)
    return _Changing(mkDynamic(start, end, func))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkActive)  #148 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #155 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def onActive(constant: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_4], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_7]], _coconut_typevar_B_4], a: Active[_coconut_typevar_A_7]) -> _coconut_typevar_B_4:  #155 (line in Coconut source)
        """
    onActive :: (a -> b) -> (Dynamic a -> b) -> Active a -> b
    """  #155 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #155 (line in Coconut source)
            if _coconut.isinstance(a, _Constant) or _coconut.isinstance(a, _Changing):  #155 (line in Coconut source)
                pass  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                _coconut.match_must_be_total(a)  #155 (line in Coconut source)
        if _coconut.isinstance(a, _Constant):  #160 (line in Coconut source)
            x = a.value  #160 (line in Coconut source)
            return constant(x)  #160 (line in Coconut source)
        if _coconut.isinstance(a, _Changing):  #161 (line in Coconut source)
            d = a.value  #161 (line in Coconut source)
            return dynamic(d)  #161 (line in Coconut source)


        raise _coconut.NotImplementedError  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('3 constant, dynamic, a')  #155 (line in Coconut source)
    def onActive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    onActive :: (a -> b) -> (Dynamic a -> b) -> Active a -> b
    """  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("constant" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Constant):  #160 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Constant and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Constant, '_Constant', 1)  #160 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                return _coconut_tail_call_of(constant)(x)  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("dynamic" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_match_args[1]  #161 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Changing):  #161 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Changing and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Changing, '_Changing', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_18[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                dynamic = _coconut_match_set_name_dynamic  #161 (line in Coconut source)
                d = _coconut_match_set_name_d  #161 (line in Coconut source)

                return _coconut_tail_call_of(dynamic)(d)  #161 (line in Coconut source)



        if _coconut_match_check_2 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onActive[A, B]', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #164 (line in Coconut source)
    def modActive(constant: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_8]], Dynamic[_coconut_typevar_B_5]], a: Active[_coconut_typevar_A_8]) -> Active[_coconut_typevar_B_5]:  #164 (line in Coconut source)
        """
    modActive :: (a -> b) -> (Dynamic a -> Dynamic b) -> Active a -> Active b
    """  #164 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #164 (line in Coconut source)
            if _coconut.isinstance(a, _Constant) or _coconut.isinstance(a, _Changing):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(a)  #164 (line in Coconut source)
        if _coconut.isinstance(a, _Constant):  #169 (line in Coconut source)
            x = a.value  #169 (line in Coconut source)
            return _Constant(constant(x))  #169 (line in Coconut source)
        if _coconut.isinstance(a, _Changing):  #170 (line in Coconut source)
            d = a.value  #170 (line in Coconut source)
            return _Changing(dynamic(d))  #170 (line in Coconut source)


        raise _coconut.NotImplementedError  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_match_params('3 constant, dynamic, a')  #164 (line in Coconut source)
    def modActive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    modActive :: (a -> b) -> (Dynamic a -> Dynamic b) -> Active a -> Active b
    """  #164 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("constant" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _Constant):  #169 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Constant and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Constant, '_Constant', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)

                return _Constant(constant(x))  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("dynamic" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_match_args[1]  #170 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Changing):  #170 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Changing and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Changing, '_Changing', 1)  #170 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_22[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                dynamic = _coconut_match_set_name_dynamic  #170 (line in Coconut source)
                d = _coconut_match_set_name_d  #170 (line in Coconut source)

                return _Changing(dynamic(d))  #170 (line in Coconut source)



        if _coconut_match_check_3 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def modActive[A, B]', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def runActive(a: Active[_coconut_typevar_A_9], t: Time) -> _coconut_typevar_A_9:  #173 (line in Coconut source)
    """
    runActive :: Active a -> Time Rational -> a
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, _coconut.operator.methodcaller("runDynamic", t), a)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runActive)  #173 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def activeStart(a: Active[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #180 (line in Coconut source)
    """
    activeStart :: Active a -> a
    -- its value at the start of its era
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, lambda d: d.runDynamic(d.era.start), a)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeStart)  #180 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def activeEnd(a: Active[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #188 (line in Coconut source)
    """
    activeEnd :: Active a -> a
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, lambda d: d.runDynamic(d.era.end), a)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeEnd)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def activeEra(a: Active[T.Any]) -> Maybe[Era]:  #195 (line in Coconut source)
    """
    activeEra :: Active a -> Maybe (Era Rational)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(const(nothing), _coconut_forward_compose(((lambda _coconut_obj: _coconut_obj.era) if TYPE_CHECKING else _coconut.operator.attrgetter("era")), Just), a)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeEra)  #195 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #202 (line in Coconut source)

def setEra(era: Era, a: Active[_coconut_typevar_A_12]) -> Active[_coconut_typevar_A_12]:  #202 (line in Coconut source)
    """
    setEra :: Era Rational -> Active a -> Active a
    """  #205 (line in Coconut source)
    return _Changing(Dynamic(era, _coconut_partial(runActive, a)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEra)  #202 (line in Coconut source)


def isConstant(a: Active[T.Any]) -> bool:  #209 (line in Coconut source)
    """
    isConstant :: Active a -> Bool
    """  #212 (line in Coconut source)
    return (_coconut.isinstance)(a, _Constant)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConstant)  #209 (line in Coconut source)


def isDynamic(a: Active[T.Any]) -> bool:  #216 (line in Coconut source)
    """
    isDynamic :: Active a -> Bool
    """  #219 (line in Coconut source)
    return (_coconut.isinstance)(a, _Changing)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDynamic)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def interval(start: Time, end: Time) -> Active[Time]:  #223 (line in Coconut source)
    """
    interval :: Fractional a => Time Rational -> Time Rational -> Active a
    -- the time itself
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(mkActive)(start, end, ident)  #228 (line in Coconut source)


#: ui :: Fractional a => Active a
#: -- the unit interval
if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #223 (line in Coconut source)


ui = interval(0, 1)  #233 (line in Coconut source)


# changing when things happen:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def stretch(by: float, a: Active[_coconut_typevar_A_13]) -> Active[_coconut_typevar_A_13]:  #239 (line in Coconut source)
    """
    stretch :: Rational -> Active a -> Active a
    -- makes something last longer
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(  #244 (line in Coconut source)
        ident, lambda d: mkDynamic(  #245 (line in Coconut source)
            d.era.start,  #246 (line in Coconut source)
            d.era.start + by * duration(d.era),  #247 (line in Coconut source)
            lambda t: d.runDynamic(d.era.start + (t - d.era.start) / by))  #248 (line in Coconut source)
        , a)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stretch)  #239 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def stretchTo(length: Duration, a: Active[_coconut_typevar_A_14]) -> Active[_coconut_typevar_A_14]:  #253 (line in Coconut source)
        """
    stretchTo :: Duration Rational -> Active a -> Active a
    """  #253 (line in Coconut source)

        if _coconut.isinstance(a, _Changing):  #260 (line in Coconut source)
            d = a.value  #261 (line in Coconut source)
            _coconut_case_a_0 = a  #261 (line in Coconut source)
            if length > 0 and duration(d.era):  #261 (line in Coconut source)
                return stretch(length / duration(d.era), _coconut_case_a_0)  #262 (line in Coconut source)
        return a  #263 (line in Coconut source)


else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 length, a', {"length": 'Duration'})  #253 (line in Coconut source)
    def stretchTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """
    stretchTo :: Duration Rational -> Active a -> Active a
    """  #253 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #253 (line in Coconut source)
        if not _coconut_match_check_4:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #258 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Changing):  #258 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_23  #258 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_24  #258 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Changing and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, _Changing, '_Changing', 1)  #258 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_25[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_4 = True  #258 (line in Coconut source)
            if _coconut_match_check_4:  #258 (line in Coconut source)
                length = _coconut_match_set_name_length  #258 (line in Coconut source)
                a = _coconut_match_set_name_a  #258 (line in Coconut source)
                d = _coconut_match_set_name_d  #258 (line in Coconut source)
                if length > 0 and duration(d.era):  #261 (line in Coconut source)

                    return _coconut_tail_call_of(stretch)(length / duration(d.era), a)  #262 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    _coconut_match_check_4 = False  #258 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #263 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_26  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_4 = True  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)
                a = _coconut_match_set_name_a  #263 (line in Coconut source)

                return a  #263 (line in Coconut source)



        if _coconut_match_check_4 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stretchTo[A]', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)




if TYPE_CHECKING:  #266 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def during(a: Active[_coconut_typevar_A_15], other: Active[T.Any]) -> Active[_coconut_typevar_A_15]:  #266 (line in Coconut source)
        """
    during :: Active a -> Active a -> Active a
    -- the first one, in the second one's era
    """  #266 (line in Coconut source)

        if _coconut.isinstance(other, _Changing):  #272 (line in Coconut source)
            d = other.value  #272 (line in Coconut source)
            return stretchTo(duration(d.era), atTime(d.era.start, a))  #272 (line in Coconut source)
        return a  #273 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('2 a, other', {"other": 'Active[T.Any]'})  #266 (line in Coconut source)
    def during(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    during :: Active a -> Active a -> Active a
    -- the first one, in the second one's era
    """  #266 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_5:  #272 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #272 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Changing):  #272 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Changing and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Changing, '_Changing', 1)  #272 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_28[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_5 = True  #272 (line in Coconut source)
            if _coconut_match_check_5:  #272 (line in Coconut source)
                a = _coconut_match_set_name_a  #272 (line in Coconut source)
                d = _coconut_match_set_name_d  #272 (line in Coconut source)

                return _coconut_tail_call_of(stretchTo)(duration(d.era), atTime(d.era.start, a))  #272 (line in Coconut source)

        if not _coconut_match_check_5:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_5 = True  #273 (line in Coconut source)
            if _coconut_match_check_5:  #273 (line in Coconut source)
                a = _coconut_match_set_name_a  #273 (line in Coconut source)

                return a  #273 (line in Coconut source)



        if _coconut_match_check_5 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def during[A]', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def shift(by: Duration, a: Active[_coconut_typevar_A_16]) -> Active[_coconut_typevar_A_16]:  #276 (line in Coconut source)
    """
    shift :: Duration Rational -> Active a -> Active a
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, _coconut_partial(shiftDynamic, by), a)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #276 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def backwards(a: Active[_coconut_typevar_A_17]) -> Active[_coconut_typevar_A_17]:  #283 (line in Coconut source)
    """
    backwards :: Active a -> Active a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(  #287 (line in Coconut source)
        ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(d.era.start + (d.era.end - t))), a)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backwards)  #283 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #292 (line in Coconut source)

def snapshot(t: Time, a: Active[_coconut_typevar_A_18]) -> Active[_coconut_typevar_A_18]:  #292 (line in Coconut source)
    """
    snapshot :: Time Rational -> Active a -> Active a
    -- always as it is at one time
    """  #296 (line in Coconut source)
    return _Constant(runActive(a, t))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snapshot)  #292 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def clamp(a: Active[_coconut_typevar_A_19]) -> Active[_coconut_typevar_A_19]:  #300 (line in Coconut source)
    """
    clamp :: Active a -> Active a
    -- keeps its first value before its era, and its last value afterwards
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(clampBefore)(clampAfter(a))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #300 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def clampBefore(a: Active[_coconut_typevar_A_20]) -> Active[_coconut_typevar_A_20]:  #308 (line in Coconut source)
    """
    clampBefore :: Active a -> Active a
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(max(t, d.era.start))), a)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampBefore)  #308 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def clampAfter(a: Active[_coconut_typevar_A_21]) -> Active[_coconut_typevar_A_21]:  #315 (line in Coconut source)
    """
    clampAfter :: Active a -> Active a
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(min(t, d.era.end))), a)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampAfter)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def trim(a: Active[T.Any]) -> Active[T.Any]:  #322 (line in Coconut source)
    """
    trim :: Monoid a => Active a -> Active a
    -- is mempty before and after its era
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(trimBefore)(trimAfter(a))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def trimBefore(a: Active[T.Any]) -> Active[T.Any]:  #330 (line in Coconut source)
    """
    trimBefore :: Monoid a => Active a -> Active a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(  #334 (line in Coconut source)
        ident,  #335 (line in Coconut source)
        lambda d: Dynamic(d.era, lambda t: Mempty() if t < d.era.start else d.runDynamic(t)),  #336 (line in Coconut source)
        a)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimBefore)  #330 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def trimAfter(a: Active[T.Any]) -> Active[T.Any]:  #341 (line in Coconut source)
    """
    trimAfter :: Monoid a => Active a -> Active a
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(  #345 (line in Coconut source)
        ident,  #346 (line in Coconut source)
        lambda d: Dynamic(d.era, lambda t: Mempty() if t > d.era.end else d.runDynamic(t)),  #347 (line in Coconut source)
        a)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimAfter)  #341 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def atTime(t: Time, a: Active[_coconut_typevar_A_22]) -> Active[_coconut_typevar_A_22]:  #352 (line in Coconut source)
    """
    atTime :: Time Rational -> Active a -> Active a
    -- shifts something so that its era starts then
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: shiftDynamic(t - d.era.start, d), a)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atTime)  #352 (line in Coconut source)


if TYPE_CHECKING:  #360 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    def after(a: Active[_coconut_typevar_A_23], other: Active[T.Any]) -> Active[_coconut_typevar_A_23]:  #360 (line in Coconut source)
        """
    after :: Active a -> Active a -> Active a
    -- shifts the first one so that it starts when the second one ends
    """  #360 (line in Coconut source)

        if _coconut.isinstance(other, _Changing):  #366 (line in Coconut source)
            d = other.value  #366 (line in Coconut source)
            return atTime(d.era.end, a)  #366 (line in Coconut source)
        return a  #367 (line in Coconut source)




else:  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    @_coconut_match_params('2 a, other', {"other": 'Active[T.Any]'})  #360 (line in Coconut source)
    def after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
        """
    after :: Active a -> Active a -> Active a
    -- shifts the first one so that it starts when the second one ends
    """  #360 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #360 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
        if not _coconut_match_check_6:  #366 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #366 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Changing):  #366 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Changing and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, _Changing, '_Changing', 1)  #366 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #366 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_30[0]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_6 = True  #366 (line in Coconut source)
            if _coconut_match_check_6:  #366 (line in Coconut source)
                a = _coconut_match_set_name_a  #366 (line in Coconut source)
                d = _coconut_match_set_name_d  #366 (line in Coconut source)

                return _coconut_tail_call_of(atTime)(d.era.end, a)  #366 (line in Coconut source)

        if not _coconut_match_check_6:  #367 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_6 = True  #367 (line in Coconut source)
            if _coconut_match_check_6:  #367 (line in Coconut source)
                a = _coconut_match_set_name_a  #367 (line in Coconut source)

                return a  #367 (line in Coconut source)





        if _coconut_match_check_6 is False:  #360 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def after[A]', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)




@_coconut_tco  #374 (line in Coconut source)
def _coconut_op_U2d_U3e_U3e(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #374 (line in Coconut source)
    """
    (->>) :: Semigroup a => Active a -> Active a -> Active a
    -- both together, where the second one starts when the first one ends
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(a, ((after)(b, a)))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3e_U3e)  #374 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    def _then(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #382 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #382 (line in Coconut source)
            if _coconut.isinstance(a, _Changing):  #382 (line in Coconut source)
                pass  #382 (line in Coconut source)
            elif _coconut.isinstance(a, _Constant):  #382 (line in Coconut source)
                _coconut.match_unhandled(a)  #382 (line in Coconut source)
                if _coconut.isinstance(b, _Constant) or _coconut.isinstance(b, _Changing):  #382 (line in Coconut source)
                    pass  #382 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut.match_must_be_total(b)  #382 (line in Coconut source)
            else:  #382 (line in Coconut source)
                _coconut.match_must_be_total(a)  #382 (line in Coconut source)
        _coconut_case_item_2 = a  #384 (line in Coconut source)
        _coconut_case_item_3 = b  #384 (line in Coconut source)
        if _coconut.bool():  #384 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Constant)  #384 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _Constant)  #384 (line in Coconut source)
            _coconut_case_a_1 = _coconut_case_item_2  #384 (line in Coconut source)
            return _coconut_case_a_1  #384 (line in Coconut source)
        _coconut_case_item_4 = a  #385 (line in Coconut source)
        _coconut_case_item_5 = b  #385 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _Constant)  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Changing)  #385 (line in Coconut source)
            x = _coconut_case_item_4.value  #385 (line in Coconut source)
            _coconut_case_d_0 = _coconut_case_item_5.value  #385 (line in Coconut source)
            return _Changing(_coconut_case_d_0.__fmap__(const(x)))  #385 (line in Coconut source)
        if _coconut.isinstance(a, _Changing):  #386 (line in Coconut source)
            _coconut_case_d_1 = a.value  #386 (line in Coconut source)
            _coconut_case_a_2 = a  #386 (line in Coconut source)
            later = (after)(b, _coconut_case_a_2)  #387 (line in Coconut source)
            era = _coconut_case_d_1.era if (_coconut.isinstance)(later, _Constant) else (_coconut_op_U3c_U3e)(_coconut_case_d_1.era, later.value.era)  #388 (line in Coconut source)
            return _Changing(Dynamic(era, lambda t: runActive(_coconut_case_a_2 if t <= _coconut_case_d_1.era.end else later, t)))  #389 (line in Coconut source)


        raise _coconut.NotImplementedError  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Active[T.Any]', "b": 'Active[T.Any]', "return": 'Active[T.Any]'})  #382 (line in Coconut source)
    def _then(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        if not _coconut_match_check_7:  #384 (line in Coconut source)
            if not TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Constant)) if _coconut_match_args_len == 2 else False  #384 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #384 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #384 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, _Constant))) and (_coconut.isinstance(_coconut_match_temp_32, _Constant)):  #384 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Constant and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, _Constant, '_Constant', 1)  #384 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Constant and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _Constant, '_Constant', 1)  #384 (line in Coconut source)
                        if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #384 (line in Coconut source)
                            if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                _coconut_match_check_7 = True  #384 (line in Coconut source)
                if _coconut_match_check_7:  #384 (line in Coconut source)
                    a = _coconut_match_set_name_a  #384 (line in Coconut source)

                    return a  #384 (line in Coconut source)

        if not _coconut_match_check_7:  #385 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #385 (line in Coconut source)
                if _coconut_match_args_len == 2:  #385 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #385 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #385 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, _Constant))) and (_coconut.isinstance(_coconut_match_temp_36, _Changing)):  #385 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Constant and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, _Constant, '_Constant', 1)  #385 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Changing and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, _Changing, '_Changing', 1)  #385 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #385 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #385 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_38[0]  #385 (line in Coconut source)
                            if not _coconut_match_kwargs:  #385 (line in Coconut source)
                                _coconut_match_check_7 = True  #385 (line in Coconut source)
                if _coconut_match_check_7:  #385 (line in Coconut source)
                    x = _coconut_match_set_name_x  #385 (line in Coconut source)
                    d = _coconut_match_set_name_d  #385 (line in Coconut source)

                    return _Changing(d.__fmap__(const(x)))  #385 (line in Coconut source)

        if not _coconut_match_check_7:  #386 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #386 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, _Changing):  #386 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_39  #386 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Changing and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, _Changing, '_Changing', 1)  #386 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_40  #386 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #386 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_41[0]  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_7 = True  #386 (line in Coconut source)
            if _coconut_match_check_7:  #386 (line in Coconut source)
                a = _coconut_match_set_name_a  #386 (line in Coconut source)
                d = _coconut_match_set_name_d  #386 (line in Coconut source)
                b = _coconut_match_set_name_b  #386 (line in Coconut source)

                later = (after)(b, a)  #387 (line in Coconut source)
                era = d.era if (_coconut.isinstance)(later, _Constant) else (_coconut_op_U3c_U3e)(d.era, later.value.era)  #388 (line in Coconut source)
                return _Changing(Dynamic(era, lambda t: runActive(a if t <= d.era.end else later, t)))  #389 (line in Coconut source)



        if _coconut_match_check_7 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _then', _coconut_match_args, _coconut_match_kwargs)  #382 (line in Coconut source)




@_coconut_tco  #392 (line in Coconut source)
def _coconut_op_U7c_U3e_U3e(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #392 (line in Coconut source)
    """
    (|>>) :: Active a -> Active a -> Active a
    -- one until its end, and then the other
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(_then)(a, b)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U3e)  #392 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #400 (line in Coconut source)

def movie(xs: _coconut.typing.Iterable[Active[_coconut_typevar_A_24]]) -> Active[_coconut_typevar_A_24]:  #400 (line in Coconut source)
    """
    movie :: [Active a] -> Active a
    -- one after the other
    """  #404 (line in Coconut source)
    return reduce(_then, xs)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(movie)  #400 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def discrete(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> Active[_coconut_typevar_A_25]:  #408 (line in Coconut source)
    """
    discrete :: [a] -> Active a
    -- each of the values for just as long, from 0 to 1
    """  #412 (line in Coconut source)
    values = tuple(xs)  #413 (line in Coconut source)
    assert values, "Data.Active.discrete must be called with a non-empty list."  #414 (line in Coconut source)
    return _coconut_tail_call_of(ui.__fmap__)(lambda t: values[max(0, min(len(values) - 1, int(t * len(values))))])  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete)  #408 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def simulate(rate: float, a: Active[_coconut_typevar_A_26]) -> T.List[_coconut_typevar_A_26]:  #418 (line in Coconut source)
    """
    simulate :: Rational -> Active a -> [a]
    -- its values during its era, with rate of them for each unit of time (or
    --  only one if it's always the same)
    """  #423 (line in Coconut source)

    def values(d: Dynamic[_coconut_typevar_A_26]) -> T.List[_coconut_typevar_A_26]:  #425 (line in Coconut source)
        step = 1 / Fraction(rate)  #426 (line in Coconut source)
        first = Fraction(d.era.start)  #427 (line in Coconut source)
        frames = int((Fraction(d.era.end) - first) / step + Fraction(1, 2))  #428 (line in Coconut source)
        times = (first + i * step for i in range(frames + 1))  #429 (line in Coconut source)
        return [d.runDynamic(int(t) if t.denominator == 1 else float(t)) for t in times]  #430 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(values, None, lambda: {"Dynamic": lambda: Dynamic, "_coconut_typevar_A_26": lambda: _coconut_typevar_A_26, "T": lambda: T})  #425 (line in Coconut source)


    if rate:  #432 (line in Coconut source)
        return _coconut_tail_call_of(onActive)(lambda x: [x,], values, a)  #432 (line in Coconut source)
    return []  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulate)  #418 (line in Coconut source)


__all__ = [  #435 (line in Coconut source)
    "Time",  #436 (line in Coconut source)
    "toTime",  #437 (line in Coconut source)
    "fromTime",  #438 (line in Coconut source)
    "Duration",  #439 (line in Coconut source)
    "toDuration",  #440 (line in Coconut source)
    "fromDuration",  #441 (line in Coconut source)
    "Era",  #442 (line in Coconut source)
    "mkEra",  #443 (line in Coconut source)
    "start",  #444 (line in Coconut source)
    "end",  #445 (line in Coconut source)
    "duration",  #446 (line in Coconut source)
    "Dynamic",  #447 (line in Coconut source)
    "mkDynamic",  #448 (line in Coconut source)
    "onDynamic",  #449 (line in Coconut source)
    "shiftDynamic",  #450 (line in Coconut source)
    "Active",  #451 (line in Coconut source)
    "mkActive",  #452 (line in Coconut source)
    "fromDynamic",  #453 (line in Coconut source)
    "isConstant",  #454 (line in Coconut source)
    "isDynamic",  #455 (line in Coconut source)
    "onActive",  #456 (line in Coconut source)
    "modActive",  #457 (line in Coconut source)
    "runActive",  #458 (line in Coconut source)
    "activeEra",  #459 (line in Coconut source)
    "setEra",  #460 (line in Coconut source)
    "atTime",  #461 (line in Coconut source)
    "activeStart",  #462 (line in Coconut source)
    "activeEnd",  #463 (line in Coconut source)
    "ui",  #464 (line in Coconut source)
    "interval",  #465 (line in Coconut source)
    "stretch",  #466 (line in Coconut source)
    "stretchTo",  #467 (line in Coconut source)
    "during",  #468 (line in Coconut source)
    "shift",  #469 (line in Coconut source)
    "backwards",  #470 (line in Coconut source)
    "snapshot",  #471 (line in Coconut source)
    "clamp",  #472 (line in Coconut source)
    "clampBefore",  #473 (line in Coconut source)
    "clampAfter",  #474 (line in Coconut source)
    "trim",  #475 (line in Coconut source)
    "trimBefore",  #476 (line in Coconut source)
    "trimAfter",  #477 (line in Coconut source)
    "after", "_coconut_op_U2d_U3e_U3e", "_coconut_op_U7c_U3e_U3e",  #478 (line in Coconut source)
    "movie",  #481 (line in Coconut source)
    "discrete",  #482 (line in Coconut source)
    "simulate"]  #483 (line in Coconut source)
