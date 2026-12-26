#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52dfd132

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_show_pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Show.Pretty (the pretty-show package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from datetime import date  #4 (line in Coconut source)
from fractions import Fraction  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Show.Pretty")  # NOQA (every name)  #8 (line in Coconut source)
from prelude.Text.Show.Pretty import *  # NOQA (every name)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #8 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("friends", 'T.List[str]')])):  #11 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('name', 'friends')  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    def __eq__(self, other):  #11 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #11 (line in Coconut source)
    def __hash__(self):  #11 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        name: str  #11 (line in Coconut source)
        friends: T.List[str]  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, friends,) = _coconut.data_field_getters(2)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'friends'))  #11 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #14 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('radius',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        radius: float  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #15 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.NamedTuple("Square", [("side", 'float')]), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('side',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        side: float  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #16 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Shape = Circle | Square  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square)  #14 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #14 (line in Coconut source)
    Shape = _coconut_union_Shape  #14 (line in Coconut source)

def test_reify():  #19 (line in Coconut source)
    assert reify([1, -2]) == Just(List([Integer("1"), Neg(Integer("2"))]))  #20 (line in Coconut source)
    assert reify((1, "a\"b", 2.5)) == Just(  #21 (line in Coconut source)
        Tuple([Integer("1"), String('"a\\"b"'), Float("2.5")]))  #22 (line in Coconut source)
    assert reify(Just(Just(3))) == Just(Con("Just", [Con("Just", [Integer("3"),]),]))  #24 (line in Coconut source)
    assert reify(()) == Just(Tuple([]))  #25 (line in Coconut source)
    assert reify(Fraction(1, 2)) == Just(Ratio(Integer("1"), Integer("2")))  #26 (line in Coconut source)
    assert reify(date(2020, 1, 2)) == Just(  #27 (line in Coconut source)
        Con("datetime.date", [Tuple([Integer("2020"), Integer("1"), Integer("2")]),]))  #28 (line in Coconut source)
    assert parseValue("[2020-01-02, 08:30:21, [t|x|]]") == Just(  #30 (line in Coconut source)
        List([Date("2020-01-02"), Time("08:30:21"), Quote("[t|x|]")]))  #31 (line in Coconut source)
    assert reify({1: "a"}) == Just(  #33 (line in Coconut source)
        Con("fromList", [List([Tuple([Integer("1"), String('"a"')]),]),]))  #34 (line in Coconut source)
    assert parseValue("P {a = 1, b = -2.0e-3}") == Just(  #36 (line in Coconut source)
        Rec("P", [("a", Integer("1")), ("b", Neg(Float("2.0e-3")))]))  #37 (line in Coconut source)
    assert parseValue("1 :| [2] `on` 3") == Just(  #39 (line in Coconut source)
        InfixCons(Integer("1"), [(":|", List([Integer("2"),])), ("`on`", Integer("3"))]))  #40 (line in Coconut source)
    assert parseValue("(:|) 'x' '\\''") == Just(  #42 (line in Coconut source)
        Con("(:|)", [Char("'x'"), Char("'\\''")]))  #43 (line in Coconut source)
    assert parseValue("<function>") == Just(Con("<function>", []))  #45 (line in Coconut source)
    assert [parseValue(s) for s in ["", "(1", "a =", "1,2", "]"]] == [nothing,] * 5  #46 (line in Coconut source)



def test_layout():  #49 (line in Coconut source)
    assert ppShow([1, 2, 3]) == "[ 1 , 2 , 3 ]"  #50 (line in Coconut source)
    assert ppShow([]) == "[]"  #51 (line in Coconut source)
    assert ppShow(Just(-1)) == "Just (-1)"  #52 (line in Coconut source)
    assert ppShow({"a": 1}) == 'fromList [ ( "a" , 1 ) ]'  #53 (line in Coconut source)
    long = ["word" * 6,] * 4  #54 (line in Coconut source)
    assert ppShow(long) == "\n".join(  #55 (line in Coconut source)
        ["[ " + show(long[0]),] + [", " + show(s) for s in long[1:]] + ["]",])  #56 (line in Coconut source)
    assert ppShowList([1, 2]) == "[ 1\n, 2\n]"  #58 (line in Coconut source)
    assert (  #59 (line in Coconut source)
        valToStr(Rec("P", [("a", Integer("1")), ("b", List([]))]))  #60 (line in Coconut source)
        == "P { a = 1 , b = [] }")  #61 (line in Coconut source)
    assert valToStr(InfixCons(Integer("1"), [(":+", Neg(Integer("2"))),])) == "1 :+ (-2)"  #63 (line in Coconut source)
    # what can't be read is left as it is
    assert prettyShown("a = ]") == "a = ]"  #65 (line in Coconut source)



def test_hiding():  #68 (line in Coconut source)
    val = T.cast(  #69 (line in Coconut source)
        Just[Value], parseValue("P {a = Secret 1, b = [Secret 2, Open 3], c = 4}")  #70 (line in Coconut source)
        ).x  #71 (line in Coconut source)
    assert (  #72 (line in Coconut source)
        valToStr(hideCon(False, (_coconut_complex_partial(_coconut.operator.eq, {1: "Secret"}, 2, ())), val))  #73 (line in Coconut source)
        == "P { b = [ _ , Open 3 ] , c = 4 }")  #74 (line in Coconut source)
    assert valToStr(hideCon(True, (_coconut_complex_partial(_coconut.operator.eq, {1: "Secret"}, 2, ())), Con("Q", [Con("Secret", []), val]))) == (  #76 (line in Coconut source)
        "Q _ P { b = [ _ , Open 3 ] , c = 4 }")  #77 (line in Coconut source)
    assert valToStr(hideCon(True, (_coconut_complex_partial(_coconut.operator.eq, {1: "Secret"}, 2, ())), Con("Q", [Con("Secret", []),]))) == "_"  #79 (line in Coconut source)
    assert (  #80 (line in Coconut source)
        show(ppHide((_coconut_complex_partial(_coconut.operator.eq, {1: "Circle"}, 2, ())), [Circle(1.0), Square(2.0)])) == "[ _ , Square 2.0 ]")  #81 (line in Coconut source)
    assert show(Just(ppHide((_coconut_complex_partial(_coconut.operator.eq, {1: "Circle"}, 2, ())), Square(2.0)))) == "Just (Square 2.0)"  #83 (line in Coconut source)



def test_deep_values():  #86 (line in Coconut source)
    nested = reduce(lambda acc, _: Just(acc), range(80), T.cast(T.Any, 0))  #87 (line in Coconut source)
    assert ppShow(nested).count("Just") == 80  #88 (line in Coconut source)
    assert (  #89 (line in Coconut source)
        (isinstance)(  #92 (line in Coconut source)
        (parseValue)(  #91 (line in Coconut source)
        show(Person("Ada", ["Mary",])))  #90 (line in Coconut source)
        , Just))  #92 (line in Coconut source)
