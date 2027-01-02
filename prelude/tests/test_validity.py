#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc26e2946

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_validity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.Validity and Data.GenValidity.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import mconcat  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.GenValidity")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Data.GenValidity import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Validity")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Data.Validity import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #10 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #10 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #10 (line in Coconut source)
from prelude.tests.helpers import raised  #11 (line in Coconut source)


class Shift(_coconut.NamedTuple("Shift", [("start", 'int'), ("end", 'int')])):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('start', 'end')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        start: int  #14 (line in Coconut source)
        end: int  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    @_coconut_tco  #15 (line in Coconut source)
    def __validity__(self) -> Validation:  #15 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([  #15 (line in Coconut source)
            genericValidate(self),  #16 (line in Coconut source)
            declare("The start is before the end", self.start < self.end)])  #17 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #15 (line in Coconut source)

class Team(_coconut.NamedTuple("Team", [("name", 'str'), ("shifts", 'T.List[Shift]')])):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('name', 'shifts')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        name: str  #21 (line in Coconut source)
        shifts: T.List[Shift]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, shifts,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'shifts'))  #21 (line in Coconut source)


_bad = Shift(9, 5)  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _passes(prop: T.Any) -> bool:  #27 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(  #27 (line in Coconut source)
        quickCheckWithResult(stdArgs._replace(chatty=False), prop)))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passes)  #27 (line in Coconut source)


def test_validate():  #32 (line in Coconut source)
    assert validate(Shift(1, 2)) == valid  #33 (line in Coconut source)
    assert validate(_bad) == invalid("The start is before the end")  #34 (line in Coconut source)
    assert validate((1, _bad)) == Validation([Location(  #35 (line in Coconut source)
        "The second element of the tuple", Violated("The start is before the end")),])  #36 (line in Coconut source)
    assert [isValid(x) for x in (  #38 (line in Coconut source)
        1,  #39 (line in Coconut source)
        "a",  #40 (line in Coconut source)
        nothing,  #41 (line in Coconut source)
        Just(_bad),  #42 (line in Coconut source)
        Right(_bad),  #43 (line in Coconut source)
        Left(1),  #44 (line in Coconut source)
        [_bad,],  #45 (line in Coconut source)
        {"a": _bad},  #46 (line in Coconut source)
        {_bad}, ()  #47 (line in Coconut source)
        )] == [True, True, True, False, False, True, False, False, False, True]  #49 (line in Coconut source)
    assert prettyValidate(Team("a", [Shift(1, 2), _bad])) == Left(  #50 (line in Coconut source)
        "Team\n \\ shifts\n  \\ The element at index 1 in the list\n"  #51 (line in Coconut source)
        + "   \\ Violated: The start is before the end")  #52 (line in Coconut source)
    assert prettyValidate(3) == Right(3)  #54 (line in Coconut source)
    assert prettyValidation(mappend(invalid("a"), invalid("b"))) == Just(  #55 (line in Coconut source)
        "Violated: a\nViolated: b")  #56 (line in Coconut source)



def test_construct():  #60 (line in Coconut source)
    assert constructValid(_bad) == nothing  #61 (line in Coconut source)
    assert constructValid(Shift(1, 2)) == Just(Shift(1, 2)) == Just(  #62 (line in Coconut source)
        constructValidUnsafe(Shift(1, 2)))  #63 (line in Coconut source)
    assert "Shift 9 5 is not valid" in str(raised(_coconut_implicit_lambda(lambda _=None: constructValidUnsafe(_bad))))  #65 (line in Coconut source)
    assert checkValidity(1) == Right(1)  #66 (line in Coconut source)
    assert checkValidity(_bad) == Left([Violated("The start is before the end"),])  #67 (line in Coconut source)
    assert trivialValidation(_bad) == valid == check(True, "x")  #68 (line in Coconut source)
    assert show(annotate(_bad, "x")) == (  #69 (line in Coconut source)
        'Validation [Location "x" (Violated "The start is before the end")]')  #70 (line in Coconut source)



def test_checks():  #74 (line in Coconut source)
    assert not isSingleLine("a\nb") and isSingleLine("ab")  #75 (line in Coconut source)
    assert prettyValidation(validateStringSingleLine("a\n")) == Just(  #76 (line in Coconut source)
        "The element at index 1 in the list\n \\ Violated: The character is not a line separator")  #77 (line in Coconut source)
    assert validationIsValid(validateNotNaN(1.0))  #79 (line in Coconut source)
    assert not validationIsValid(validateNotNaN(float("nan")))  #80 (line in Coconut source)
    assert not validationIsValid(validateNotInfinite(float("-inf")))  #81 (line in Coconut source)
    assert isUtf16SurrogateCodePoint("\ud800") and not isUtf16SurrogateCodePoint("a")  #82 (line in Coconut source)
    assert validateCharNotUtf16SurrogateCodePoint("a") == valid  #83 (line in Coconut source)



def test_properties():  #86 (line in Coconut source)
    assert _passes(forAllValid(Shift, lambda x: x.start < x.end))  #87 (line in Coconut source)
    assert _passes(producesValid(lambda x: Shift(x.start - 1, x.end), Shift))  #88 (line in Coconut source)
    assert not _passes(producesValid(lambda x: Shift(x.end, x.start), Shift))  #89 (line in Coconut source)
    assert _passes(  #90 (line in Coconut source)
        producesValid2(lambda x, y: Shift(x.start, max(x.end, y.end)), Shift, Shift))  #91 (line in Coconut source)
    assert _passes(validIfSucceeds(constructValid, T.cast(T.Any, Shift)))  #93 (line in Coconut source)
    assert all((isValid(x) for x in shrinkValid(Shift, Shift(3, 20))))  #94 (line in Coconut source)
