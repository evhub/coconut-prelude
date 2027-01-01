#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x997bb5fc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/FitSpec/Engine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.Engine: tests sets of properties with mutants, and finds which
of them are needed.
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



import time as _time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.show import showsPrec  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import mutants  #11 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _arguments_of  #12 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _tested  #12 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #12 (line in Coconut source)
from prelude.Test.LeanCheck.Core import products  #12 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #12 (line in Coconut source)


class Property():  #15 (line in Coconut source)
    """
    type Property = [([String],Bool)]
    """  #18 (line in Coconut source)

    def __init__(self, prop: T.Any) -> None:  #20 (line in Coconut source)
        self.prop = prop  #21 (line in Coconut source)


    def __repr__(self) -> str:  #23 (line in Coconut source)
        return f"<Property {self.prop}>"  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)

def property(prop: T.Any) -> Property:  #26 (line in Coconut source)
    """
    property :: Testable a => a -> Property
    -- a function that's True for any arguments, whose parameters have types
    """  #30 (line in Coconut source)
    return Property(prop)  #31 (line in Coconut source)


#: the properties of a function, or a tuple of them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #26 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    Properties = _coconut.TypeAliasType("Properties", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Property]]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Properties = _coconut_type_alias('Properties', '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Property]]', _coconut.globals())  #35 (line in Coconut source)



def _prop_of(p: T.Any) -> T.Any:  #38 (line in Coconut source)
    return p.prop if (_coconut.isinstance)(p, Property) else p  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prop_of)  #38 (line in Coconut source)


class _Source():  #41 (line in Coconut source)
    """The arguments that a property is tested with, whichever mutant it's about."""  #42 (line in Coconut source)

    def __init__(self, prop: T.Any) -> None:  #44 (line in Coconut source)
        self.prop = prop  #45 (line in Coconut source)
        # (a property that gives another one needs to be asked for each mutant)
        types = _arguments_of(prop) if callable(prop) else []  #47 (line in Coconut source)
        first = next(flattenT(products(map(tiers, types))), ())  #48 (line in Coconut source)
        got = safe_call(prop, *first) if callable(prop) else None  #49 (line in Coconut source)
        self.flat: bool = got is not None and not callable(got.result)  #50 (line in Coconut source)
        self.args: _coconut.typing.Iterable[T.Any] = reiterable(  #51 (line in Coconut source)
            flattenT(products(map(tiers, types)))  #52 (line in Coconut source)
            if self.flat  #53 (line in Coconut source)
            else flattenT(_tested(prop)))  #54 (line in Coconut source)


    def count(self, n: int) -> int:  #57 (line in Coconut source)
        return sum((1 for _ in _coconut_iter_getitem(self.args, _coconut.slice(None, n))))  #57 (line in Coconut source)


    def holds(self, prop: T.Any, start: int, stop: int) -> bool:  #59 (line in Coconut source)
        """Whether a property of a mutant passes these tests, without errors."""  #60 (line in Coconut source)
        _coconut_where_ok_0 = safe_call(  #62 (line in Coconut source)
            lambda: all((prop(*args) for args in _coconut_iter_getitem(self.args, _coconut.slice(start, stop)))) if self.flat  #63 (line in Coconut source)
            else all((run() for _, run in _coconut_iter_getitem(flattenT(_tested(prop)), _coconut.slice(start, stop)))))  #64 (line in Coconut source)


        return _coconut_where_ok_0.error is None and _coconut_where_ok_0.result is True  #61 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

def propertiesNTests(n: int, properties: _coconut.typing.Sequence[Property]) -> _coconut.typing.Sequence[int]:  #68 (line in Coconut source)
    """
    propertiesNTests :: Int -> [Property] -> [Int]
    -- how many tests each of them has, up to n
    """  #72 (line in Coconut source)
    return [_Source(_prop_of(p)).count(n) for p in properties]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertiesNTests)  #68 (line in Coconut source)


def propertiesTestsExhausted(n: int, properties: _coconut.typing.Sequence[Property]) -> _coconut.typing.Sequence[bool]:  #76 (line in Coconut source)
    """
    propertiesTestsExhausted :: Int -> [Property] -> [Bool]
    """  #79 (line in Coconut source)
    return [tests <= n for tests in propertiesNTests(n + 1, properties)]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertiesTestsExhausted)  #76 (line in Coconut source)


def propertyHolds(n: int, p: Property) -> bool:  #83 (line in Coconut source)
    """
    propertyHolds :: Int -> Property -> Bool
    """  #86 (line in Coconut source)
    return propertyCE(n, p) == nothing  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertyHolds)  #83 (line in Coconut source)


def propertiesHold(n: int, properties: _coconut.typing.Sequence[Property]) -> bool:  #90 (line in Coconut source)
    """
    propertiesHold :: Int -> [Property] -> Bool
    """  #93 (line in Coconut source)
    return all((propertyHolds(n, p) for p in properties))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertiesHold)  #90 (line in Coconut source)


def propertyCE(n: int, p: Property) -> Maybe[str]:  #97 (line in Coconut source)
    """
    propertyCE :: Int -> Property -> Maybe String
    -- arguments that a property is False for
    """  #101 (line in Coconut source)
    return next((  #102 (line in Coconut source)
            Just(" ".join([showsPrec(11, x)("") for x in args]))  #104 (line in Coconut source)
            for args, run in _coconut_iter_getitem(flattenT(_tested(_prop_of(p))), _coconut.slice(None, n))  #105 (line in Coconut source)
            if safe_call(run).result is not True),  #106 (line in Coconut source)
        nothing)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertyCE)  #97 (line in Coconut source)


def propertiesCE(n: int, properties: _coconut.typing.Sequence[Property]) -> Maybe[str]:  #112 (line in Coconut source)
    """
    propertiesCE :: Int -> [Property] -> Maybe String
    -- the same for some of them, after the property's number
    """  #116 (line in Coconut source)
    return next((  #117 (line in Coconut source)
            found.__fmap__(f"{number}:  ".__add__)  #119 (line in Coconut source)
            for number, p in enumerate(properties, 1)  #120 (line in Coconut source)
            for found in [propertyCE(n, p),]  #121 (line in Coconut source)
            if found != nothing),  #122 (line in Coconut source)
        nothing)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(propertiesCE)  #112 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', '_coconut.typing.Sequence[int]', '_coconut.typing.Sequence[_coconut_typevar_A_0]', 'Maybe[_coconut_typevar_A_0]', 'int', 'int', 'int', 'int', 'int', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('sets', 'implied', 'survivors', 'smallestSurvivor', 'nSurvivors', 'nKilled', 'totalMutants', 'score', 'maxTests', 'mutantsExhausted')  #128 (line in Coconut source)
        def __new__(cls,  #128 (line in Coconut source)
            sets: '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]',  #129 (line in Coconut source)
            implied: '_coconut.typing.Sequence[int]',  #130 (line in Coconut source)
            survivors: '_coconut.typing.Sequence[_coconut_typevar_A_0]',  #131 (line in Coconut source)
            smallestSurvivor: 'Maybe[_coconut_typevar_A_0]',  #132 (line in Coconut source)
            nSurvivors: 'int',  #133 (line in Coconut source)
            nKilled: 'int',  #134 (line in Coconut source)
            totalMutants: 'int',  #135 (line in Coconut source)
            score: 'int',  #136 (line in Coconut source)
            maxTests: 'int',  #137 (line in Coconut source)
            mutantsExhausted: 'bool'):  #138 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def sets(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def implied(self) -> '_coconut.typing.Sequence[int]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def survivors(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def smallestSurvivor(self) -> 'Maybe[_coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def nSurvivors(self) -> 'int':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def nKilled(self) -> 'int':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def totalMutants(self) -> 'int':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def score(self) -> 'int':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def maxTests(self) -> 'int':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def mutantsExhausted(self) -> 'bool':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.NamedTuple("Result", [("sets", '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]'), ("implied", '_coconut.typing.Sequence[int]'), ("survivors", '_coconut.typing.Sequence[_coconut_typevar_A_0]'), ("smallestSurvivor", 'Maybe[_coconut_typevar_A_0]'), ("nSurvivors", 'int'), ("nKilled", 'int'), ("totalMutants", 'int'), ("score", 'int'), ("maxTests", 'int'), ("mutantsExhausted", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class Result(_coconut_data_fields_Result[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
    """
    data Result a = Result { sets :: [[Int]], … }
    -- what some sets of properties, which the same mutants survive, are worth:
    --  sets are the smallest of them, and implied the other properties in
    --  them. The score is the percentage of mutants that they kill.
    """  #145 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('sets', 'implied', 'survivors', 'smallestSurvivor', 'nSurvivors', 'nKilled', 'totalMutants', 'score', 'maxTests', 'mutantsExhausted')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        sets: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #128 (line in Coconut source)
        implied: _coconut.typing.Sequence[int]  #128 (line in Coconut source)
        survivors: _coconut.typing.Sequence[_coconut_typevar_A_0]  #128 (line in Coconut source)
        smallestSurvivor: Maybe[_coconut_typevar_A_0]  #128 (line in Coconut source)
        nSurvivors: int  #128 (line in Coconut source)
        nKilled: int  #128 (line in Coconut source)
        totalMutants: int  #128 (line in Coconut source)
        score: int  #128 (line in Coconut source)
        maxTests: int  #128 (line in Coconut source)
        mutantsExhausted: bool  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sets, implied, survivors, smallestSurvivor, nSurvivors, nKilled, totalMutants, score, maxTests, mutantsExhausted,) = _coconut.data_field_getters(10)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sets', 'implied', 'survivors', 'smallestSurvivor', 'nSurvivors', 'nKilled', 'totalMutants', 'score', 'maxTests', 'mutantsExhausted'))  #128 (line in Coconut source)

class _Progress(_coconut.NamedTuple("_Progress", [("rows", '_coconut.typing.Sequence[_coconut.typing.Sequence[bool]]'), ("extra", '_coconut.typing.Sequence[_coconut.typing.Sequence[bool]]'), ("tests", 'int')])):  #148 (line in Coconut source)
    """Which properties hold for each mutant, after so many tests."""  #149 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('rows', 'extra', 'tests')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        rows: _coconut.typing.Sequence[_coconut.typing.Sequence[bool]]  #148 (line in Coconut source)
        extra: _coconut.typing.Sequence[_coconut.typing.Sequence[bool]]  #148 (line in Coconut source)
        tests: int  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, extra, tests,) = _coconut.data_field_getters(3)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'extra', 'tests'))  #148 (line in Coconut source)

class _Mutants():  #152 (line in Coconut source)
    """Mutants of a function, and what's known about them, for any number of them."""  #153 (line in Coconut source)

    def __init__(  #155 (line in Coconut source)
        self,  #156 (line in Coconut source)
        extra: _coconut.typing.Sequence[T.Any],  #157 (line in Coconut source)
        f: T.Any,  #158 (line in Coconut source)
        properties: Properties,  #159 (line in Coconut source)
        tp: T.Any  #160 (line in Coconut source)
        ) -> None:  #161 (line in Coconut source)
        self.extra = extra  #162 (line in Coconut source)
        self.properties = properties  #163 (line in Coconut source)
        # (the first is f itself)
        self.mutants: _coconut.typing.Iterable[T.Any] = reiterable(_coconut_iter_getitem(mutants(f, tp), _coconut.slice(1, None)))  #165 (line in Coconut source)
        self.sources: _coconut.typing.Sequence[_Source] = [_Source(_prop_of(p)) for p in properties(f)]  #166 (line in Coconut source)


    def go_on(  #168 (line in Coconut source)
        self,  #169 (line in Coconut source)
        known: _Progress,  #170 (line in Coconut source)
        nMutants: int,  #171 (line in Coconut source)
        nTests: int,  #172 (line in Coconut source)
        deadline: float=float("inf")) -> _coconut.typing.Optional[_Progress]:  #173 (line in Coconut source)
        """More tests of more mutants, unless there's no time for them."""  #175 (line in Coconut source)
        _coconut_where_generated_0 = list(_coconut_iter_getitem(self.mutants, _coconut.slice(None, nMutants)))  #180 (line in Coconut source)
        _coconut_where_nothing_yet_0 = [True for _ in self.sources]  #181 (line in Coconut source)
        _coconut_where_todo_0 = [*(  #182 (line in Coconut source)
                (mutant, known.rows[n], known.tests) if n < len(known.rows)  #184 (line in Coconut source)
                else (mutant, _coconut_where_nothing_yet_0, 0)  #185 (line in Coconut source)
                for n, mutant in enumerate(_coconut_where_generated_0)), *(  #186 (line in Coconut source)
                (mutant, row, known.tests)  #189 (line in Coconut source)
                for mutant, row in zip(  #190 (line in Coconut source)
                    self.extra, known.extra or [_coconut_where_nothing_yet_0 for _ in self.extra]))]  #191 (line in Coconut source)
        _coconut_where_rows_0 = [  #195 (line in Coconut source)
            self.tested(mutant, row, start, nTests)  #196 (line in Coconut source)
            for mutant, row, start in takewhile(  #197 (line in Coconut source)
                (lambda _: _time.monotonic() < deadline), _coconut_where_todo_0)]  #198 (line in Coconut source)

        return (  #176 (line in Coconut source)
            None if len(_coconut_where_rows_0) < len(_coconut_where_todo_0)  #177 (line in Coconut source)
            else _Progress(_coconut_where_rows_0[:len(_coconut_where_generated_0)], _coconut_where_rows_0[len(_coconut_where_generated_0):], nTests))  #178 (line in Coconut source)


    def tested(self, mutant: T.Any, row: _coconut.typing.Sequence[bool], start: int, stop: int) -> _coconut.typing.Sequence[bool]:  #202 (line in Coconut source)
        """Which properties hold for a mutant, of those that did so far."""  #203 (line in Coconut source)
        return [  #204 (line in Coconut source)
            so_far and source.holds(_prop_of(p), start, stop)  #205 (line in Coconut source)
            for so_far, source, p in zip(row, self.sources, self.properties(mutant))]  #206 (line in Coconut source)


    def results(self, found: _Progress) -> _coconut.typing.Sequence[Result[T.Any]]:  #209 (line in Coconut source)
        """
        What each set of properties is worth, from those that the fewest mutants
        survive on.
        """  #213 (line in Coconut source)
        _coconut_where_rows_1 = [*found.rows, *found.extra]  #227 (line in Coconut source)
        _coconut_where_tested_0 = [*_coconut_iter_getitem(self.mutants, _coconut.slice(None, len(found.rows))), *self.extra]  #228 (line in Coconut source)
        _coconut_where_exhausted_0 = not [*_coconut_iter_getitem(self.mutants, _coconut.slice(len(found.rows), len(found.rows) + 1)),]  #229 (line in Coconut source)
        _coconut_where_row_of_0 = lambda chosen: tuple((all((row[n] for n in chosen)) for row in _coconut_where_rows_1))  #230 (line in Coconut source)


        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(sum(bits)) for [bits, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #224 (line in Coconut source)
        else:  #214 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #214 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
                if TYPE_CHECKING:  #214 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut.unmatched  #214 (line in Coconut source)
                    bits = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #214 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #214 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #214 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((bits, _))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #214 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #214 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((bits, _))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
                _coconut_match_set_name_bits = _coconut_match_temp_0[0]  #214 (line in Coconut source)
                if _coconut_match_kwargs:  #214 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((bits, _))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #214 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #214 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((bits, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
                return sum(bits)  #224 (line in Coconut source)

        return [_result(  #215 (line in Coconut source)
                sets,  #216 (line in Coconut source)
                [m for m, lives in zip(_coconut_where_tested_0, bits) if lives],  #217 (line in Coconut source)
                len(_coconut_where_tested_0),  #218 (line in Coconut source)
                found.tests, _coconut_where_exhausted_0)  #219 (line in Coconut source)
            for bits, sets in sorted(  #222 (line in Coconut source)
                sorted(collectby(_coconut_where_row_of_0, _subsets(range(len(self.sources)))).items()),  #223 (line in Coconut source)
                key=(((lambda _coconut_lambda_arg_0: ([(sum(bits)) for [bits, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))]  #224 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #230 (line in Coconut source)

def _subsets(xs: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[int]]:  #233 (line in Coconut source)
    """
    subsets :: [a] -> [[a]]
    """  #236 (line in Coconut source)
    _coconut_where_rest_0 = _subsets(xs[1:]) if xs else []  #238 (line in Coconut source)


    return [*([xs[0], *ys] for ys in _coconut_where_rest_0), *_coconut_where_rest_0] if xs else [[],]  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subsets)  #233 (line in Coconut source)


def contains(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> bool:  #241 (line in Coconut source)
    """
    contains :: Eq a => [a] -> [a] -> Bool
    """  #244 (line in Coconut source)
    return all((y in xs for y in ys))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #241 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #248 (line in Coconut source)

def _filterU(keep: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], bool], xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #248 (line in Coconut source)
    """
    filterU :: (a -> a -> Bool) -> [a] -> [a]
    -- without what any value before says not to keep
    """  #252 (line in Coconut source)
    return reduce(  #253 (line in Coconut source)
        lambda kept, x: [*kept, x] if all((keep(y, x) for y in kept)) else kept, xs, [])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filterU)  #248 (line in Coconut source)


def _result(  #258 (line in Coconut source)
    sets: _coconut.typing.Sequence[_coconut.typing.Sequence[int]],  #259 (line in Coconut source)
    survivors: _coconut.typing.Sequence[T.Any],  #260 (line in Coconut source)
    total: int,  #261 (line in Coconut source)
    nTests: int,  #262 (line in Coconut source)
    exhausted: bool  #263 (line in Coconut source)
    ) -> Result[T.Any]:  #264 (line in Coconut source)
    """
    processRawResult :: Bool -> Int -> [[Int]] -> [(a,Bool)] -> Result a
    """  #267 (line in Coconut source)
    _coconut_where_smallest_0 = _filterU(lambda xs, ys: not (contains)(ys, xs), sorted(sets, key=len))  #283 (line in Coconut source)


    return Result(  #268 (line in Coconut source)
        [[n + 1 for n in chosen] for chosen in _coconut_where_smallest_0], [  #269 (line in Coconut source)
            n + 1 for n in dict.fromkeys(flatten(sets))  #271 (line in Coconut source)
            if n not in frozenset(flatten(_coconut_where_smallest_0))],  #272 (line in Coconut source)
        survivors,  #274 (line in Coconut source)
        Just(survivors[0]) if survivors else nothing,  #275 (line in Coconut source)
        len(survivors),  #276 (line in Coconut source)
        total - len(survivors),  #277 (line in Coconut source)
        total,  #278 (line in Coconut source)
        (total - len(survivors)) * 100 // max(total, 1),  #279 (line in Coconut source)
        nTests,  #280 (line in Coconut source)
        exhausted)  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #258 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def getResults(  #286 (line in Coconut source)
    f: T.Any,  #287 (line in Coconut source)
    properties: Properties,  #288 (line in Coconut source)
    nMutants: int,  #289 (line in Coconut source)
    nTests: int,  #290 (line in Coconut source)
    tp: T.Any=None) -> _coconut.typing.Sequence[Result[T.Any]]:  #291 (line in Coconut source)
    """
    getResults :: Mutable a => a -> (a -> [Property]) -> Int -> Int -> Results a
    -- tests mutants of f, with so many tests of each property
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(getResultsExtra)([], f, properties, nMutants, nTests, tp)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResults)  #286 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def getResultsExtra(  #300 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #301 (line in Coconut source)
    f: T.Any,  #302 (line in Coconut source)
    properties: Properties,  #303 (line in Coconut source)
    nMutants: int,  #304 (line in Coconut source)
    nTests: int,  #305 (line in Coconut source)
    tp: T.Any=None) -> _coconut.typing.Sequence[Result[T.Any]]:  #306 (line in Coconut source)
    """
    getResultsExtra :: Mutable a => [a] -> a -> (a -> [Property]) -> Int -> Int -> Results a
    -- with these mutants too
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(getResultsExtraTimeout)(0, extra, f, properties, nMutants, nTests, tp)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResultsExtra)  #300 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def getResultsExtraTimeout(  #315 (line in Coconut source)
    timeout: float,  #316 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #317 (line in Coconut source)
    f: T.Any,  #318 (line in Coconut source)
    properties: Properties,  #319 (line in Coconut source)
    nMutants: int,  #320 (line in Coconut source)
    nTests: int,  #321 (line in Coconut source)
    tp: T.Any=None) -> _coconut.typing.Sequence[Result[T.Any]]:  #322 (line in Coconut source)
    """
    getResultsExtraTimeout :: Mutable a => Int -> [a] -> a -> (a -> [Property]) -> Int -> Int -> IO (Results a)
    -- with more and more mutants and tests, for so many seconds, if it isn't 0.
    --  (Haskell's is in IO; this is only for the time that it takes.)
    """  #328 (line in Coconut source)
    _coconut_where_started_0 = _time.monotonic()  #333 (line in Coconut source)
    _coconut_where_tried_0 = _Mutants(extra, f, properties, tp)  #334 (line in Coconut source)
    _coconut_where_first_0 = T.cast(_Progress, _coconut_where_tried_0.go_on(_Progress([], [], 0), nMutants, nTests))  #335 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tried_0.results)(  #329 (line in Coconut source)
        _coconut_where_first_0 if not timeout  #330 (line in Coconut source)
        else _until(_coconut_where_tried_0, _coconut_where_first_0, nMutants, nTests, _coconut_where_started_0 + timeout))  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResultsExtraTimeout)  #315 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _until(  #338 (line in Coconut source)
    tried: _Mutants,  #339 (line in Coconut source)
    known: _Progress,  #340 (line in Coconut source)
    nMutants: int,  #341 (line in Coconut source)
    nTests: int,  #342 (line in Coconut source)
    deadline: float  #343 (line in Coconut source)
    ) -> _Progress:  #344 (line in Coconut source)
    """Goes on for as long as there's time, and something new to test."""  #345 (line in Coconut source)
    while True:  #338 (line in Coconut source)
        _coconut_where_mutants__0 = nMutants + nMutants // 2  #350 (line in Coconut source)
        _coconut_where_tests_0 = nTests + nTests // 2  #351 (line in Coconut source)
        _coconut_where_more_0 = tried.go_on(known, _coconut_where_mutants__0, _coconut_where_tests_0, deadline)  #352 (line in Coconut source)
        _coconut_where_exhausted_1 = (  #353 (line in Coconut source)
            _coconut_where_more_0 is not None  #354 (line in Coconut source)
            and len(_coconut_where_more_0.rows) == len(known.rows)  #355 (line in Coconut source)
            and all((source.count(nTests + 1) <= nTests for source in tried.sources)))  #356 (line in Coconut source)


        if _coconut_where_more_0 is None or _coconut_where_exhausted_1:  #347 (line in Coconut source)
            return known  #347 (line in Coconut source)
        try:  #348 (line in Coconut source)
            _coconut_tre_check_0 = _until is _coconut_recursive_func_0  #348 (line in Coconut source)
        except _coconut.NameError:  #348 (line in Coconut source)
            _coconut_tre_check_0 = False  #348 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #348 (line in Coconut source)
            (tried, known, nMutants, nTests, deadline,) = (tried, _coconut_where_more_0, _coconut_where_mutants__0, _coconut_where_tests_0, deadline,)  #348 (line in Coconut source)
            continue  #348 (line in Coconut source)
        else:  #348 (line in Coconut source)
            return _coconut_tail_call_of(_until)(tried, _coconut_where_more_0, _coconut_where_mutants__0, _coconut_where_tests_0, deadline)  #348 (line in Coconut source)
        return None  #338 (line in Coconut source)

_coconut_recursive_func_0 = _until  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #338 (line in Coconut source)


def minimal(results: _coconut.typing.Sequence[Result[T.Any]]) -> bool:  #360 (line in Coconut source)
    """
    minimal :: Results a -> Bool
    -- whether all of the properties are needed
    """  #364 (line in Coconut source)
    return not results[0].implied and len(results[0].sets) == 1  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimal)  #360 (line in Coconut source)


def complete(results: _coconut.typing.Sequence[Result[T.Any]]) -> bool:  #368 (line in Coconut source)
    """
    complete :: Results a -> Bool
    -- whether no mutant survives
    """  #372 (line in Coconut source)
    return results[0].nSurvivors == 0  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #368 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #376 (line in Coconut source)

def filterNonCanon(results: _coconut.typing.Sequence[Result[_coconut_typevar_A_2]]) -> _coconut.typing.Sequence[Result[_coconut_typevar_A_2]]:  #376 (line in Coconut source)
    """
    filterNonCanon :: [Result a] -> [Result a]
    -- without the sets that have one in them that's equal to a smaller one
    """  #380 (line in Coconut source)
    return reduce(_without_known, results, [])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterNonCanon)  #376 (line in Coconut source)


def _without_known(kept: _coconut.typing.Sequence[Result[T.Any]], result: Result[T.Any]) -> _coconut.typing.Sequence[Result[T.Any]]:  #384 (line in Coconut source)
    _coconut_where_sets_0 = [  #387 (line in Coconut source)
        chosen for chosen in result.sets  #388 (line in Coconut source)
        if not any(  #389 (line in Coconut source)
            ((contains)(chosen, other) for before in kept for other in before.sets[1:]))]  #390 (line in Coconut source)


    return ([*kept, result._replace(sets=_coconut_where_sets_0)] if _coconut_where_sets_0 else kept)  #385 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_known)  #384 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #395 (line in Coconut source)

def reduceImplications(results: _coconut.typing.Sequence[Result[_coconut_typevar_A_3]]) -> _coconut.typing.Sequence[Result[_coconut_typevar_A_3]]:  #395 (line in Coconut source)
    """
    reduceImplications :: [Result a] -> [Result a]
    -- without what's implied by part of a set already
    """  #399 (line in Coconut source)
    return [  #400 (line in Coconut source)
        result._replace(implied=[  #401 (line in Coconut source)
            n for n in result.implied  #402 (line in Coconut source)
            if not any(  #403 (line in Coconut source)
                (n in before.implied  #404 (line in Coconut source)
                and any(((contains)(ys, xs) for xs in before.sets for ys in result.sets))  #405 (line in Coconut source)
                for before in results[:place]))])  #406 (line in Coconut source)
        for place, result in enumerate(results)]  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reduceImplications)  #395 (line in Coconut source)


class Conjecture(_coconut.NamedTuple("Conjecture", [("isEq", 'bool'), ("isIm", 'bool'), ("cleft", '_coconut.typing.Sequence[int]'), ("cright", '_coconut.typing.Sequence[int]'), ("cscore", 'int'), ("cnKilled", 'int'), ("cnSurvivors", 'int')])):  #413 (line in Coconut source)
    """
    data Conjecture = Conjecture { isEq :: Bool, … }
    -- that two sets of properties are equivalent, or that one implies another
    """  #425 (line in Coconut source)


    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('isEq', 'isIm', 'cleft', 'cright', 'cscore', 'cnKilled', 'cnSurvivors')  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        isEq: bool  #413 (line in Coconut source)
        isIm: bool  #413 (line in Coconut source)
        cleft: _coconut.typing.Sequence[int]  #413 (line in Coconut source)
        cright: _coconut.typing.Sequence[int]  #413 (line in Coconut source)
        cscore: int  #413 (line in Coconut source)
        cnKilled: int  #413 (line in Coconut source)
        cnSurvivors: int  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isEq, isIm, cleft, cright, cscore, cnKilled, cnSurvivors,) = _coconut.data_field_getters(7)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isEq', 'isIm', 'cleft', 'cright', 'cscore', 'cnKilled', 'cnSurvivors'))  #413 (line in Coconut source)

def conjectures(results: _coconut.typing.Sequence[Result[T.Any]]) -> _coconut.typing.Sequence[Conjecture]:  #428 (line in Coconut source)
    """
    conjectures :: [Result a] -> [Conjecture]
    -- the likeliest first, which are those that kill about half of the mutants
    """  #432 (line in Coconut source)
    return [  #433 (line in Coconut source)
        conjecture  #434 (line in Coconut source)
        for result in sorted(  #435 (line in Coconut source)
            reduceImplications(filterNonCanon(results[::-1])),  #436 (line in Coconut source)
            key=(lambda r: abs(50 - r.score)))  #437 (line in Coconut source)
        for conjecture in _conjectures_of(result)]  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjectures)  #428 (line in Coconut source)


def _conjectures_of(r: Result[T.Any]) -> _coconut.typing.Sequence[Conjecture]:  #443 (line in Coconut source)
    return [  #444 (line in Coconut source)
        Conjecture(equal, not equal, r.sets[0], right, r.score, r.nKilled, r.nSurvivors)  #445 (line in Coconut source)
        for equal, right in [  #446 (line in Coconut source)
            *((True, chosen) for chosen in r.sets[1:]),  #447 (line in Coconut source)
            *([(False, r.implied),] if r.implied else [])]]  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjectures_of)  #443 (line in Coconut source)


__all__ = [  #453 (line in Coconut source)
    "complete",  #454 (line in Coconut source)
    "Conjecture",  #455 (line in Coconut source)
    "conjectures",  #456 (line in Coconut source)
    "contains",  #457 (line in Coconut source)
    "filterNonCanon",  #458 (line in Coconut source)
    "getResults",  #459 (line in Coconut source)
    "getResultsExtra",  #460 (line in Coconut source)
    "getResultsExtraTimeout",  #461 (line in Coconut source)
    "minimal",  #462 (line in Coconut source)
    "Properties",  #463 (line in Coconut source)
    "propertiesCE",  #464 (line in Coconut source)
    "propertiesHold",  #465 (line in Coconut source)
    "propertiesNTests",  #466 (line in Coconut source)
    "propertiesTestsExhausted",  #467 (line in Coconut source)
    "Property",  #468 (line in Coconut source)
    "property",  #469 (line in Coconut source)
    "propertyCE",  #470 (line in Coconut source)
    "propertyHolds",  #471 (line in Coconut source)
    "reduceImplications",  #472 (line in Coconut source)
    "Result"]  #473 (line in Coconut source)
