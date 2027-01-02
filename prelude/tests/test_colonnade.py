#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x728d9770

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_colonnade.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Colonnade: columns, tables as text, and headers over several columns."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



from prelude.base.classes import fmap  #3 (line in Coconut source)
from prelude.base.classes import mconcat  #3 (line in Coconut source)
from prelude.base.types import Just  #4 (line in Coconut source)
from prelude.base.types import nothing  #4 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Colonnade")  # NOQA (all of it is tested)  #5 (line in Coconut source)
from prelude.Colonnade import *  # NOQA (all of it is tested)  #5 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #5 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Colonnade.Encode")  # NOQA (all of it is tested)  #6 (line in Coconut source)
from prelude.Colonnade.Encode import *  # NOQA (all of it is tested)  #6 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #6 (line in Coconut source)
from prelude.Colonnade.Encode import _size_of  # NOQA (private)  #7 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #8 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #8 (line in Coconut source)
from prelude.Data.Profunctor import lmap  #9 (line in Coconut source)
from prelude.tests.helpers import raised  #10 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #13 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('name', 'age')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        name: str  #13 (line in Coconut source)
        age: int  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #13 (line in Coconut source)

people = [Person("David", 63), Person("Ava", 34)]  #15 (line in Coconut source)
person: Colonnade[Person, str] = mconcat(  #16 (line in Coconut source)
    [headed("Name", ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))), headed("Age", _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), (str, 0, False)))])  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)
ages: Colonnade[Person, str] = headed("Age", _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), (str, 0, False)))  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


def _drawn(*rows: str) -> str:  #22 (line in Coconut source)
    return "".join([row_ + "\n" for row_ in rows])  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #22 (line in Coconut source)


def test_ascii() -> None:  #25 (line in Coconut source)
    assert ascii(person, people) == _drawn(  #26 (line in Coconut source)
        "+-------+-----+",  #27 (line in Coconut source)
        "| Name  | Age |",  #28 (line in Coconut source)
        "+-------+-----+",  #29 (line in Coconut source)
        "| David | 63  |",  #30 (line in Coconut source)
        "| Ava   | 34  |",  #31 (line in Coconut source)
        "+-------+-----+")  #32 (line in Coconut source)
    assert ascii(person, []) == _drawn(  #34 (line in Coconut source)
        "+------+-----+", "| Name | Age |", "+------+-----+", "+------+-----+")  #35 (line in Coconut source)
    assert ascii(toHeadless(ages), people) == _drawn(  #37 (line in Coconut source)
        "+----+", "| 63 |", "| 34 |", "+----+")  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ascii)  #25 (line in Coconut source)


def test_columns() -> None:  #42 (line in Coconut source)
    assert row(ident, fromMaybe("-", person), Just(people[0])) == ["David", "63"]  #43 (line in Coconut source)
    assert row(ident, fromMaybe("-", person), nothing) == ["-", "-"]  #44 (line in Coconut source)
    letters: Colonnade[Person, str] = columns((lambda c, x: c * x.age), Headed, "ab")  #45 (line in Coconut source)
    assert header(ident, letters) == ["a", "b"]  #46 (line in Coconut source)
    assert row(ident, letters, Person("", 2)) == ["aa", "bb"]  #47 (line in Coconut source)
    old = bool_(Headed("Old"), (_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), ((_coconut_complex_partial(_coconut.operator.gt, {1: 40}, 2, ())), 0, False))), const("yes"), const("no"))  #48 (line in Coconut source)
    assert [row(ident, old, x) for x in people] == [["yes",], ["no",]]  #49 (line in Coconut source)
    young = _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age")), ((_coconut_complex_partial(_coconut.operator.lt, {1: 40}, 2, ())), 0, False))  #50 (line in Coconut source)
    assert row(ident, replaceWhen("?", young, person), people[1]) == ["?", "?"]  #51 (line in Coconut source)
    assert row(ident, modifyWhen(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), young, person), people[0]) == ["David", "63"]  #52 (line in Coconut source)
    assert row(ident, modifyWhen(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), young, person), people[1]) == ["AVA", "34"]  #53 (line in Coconut source)
    assert header(ident, mapHeaderContent(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), person)) == ["NAME", "AGE"]  #54 (line in Coconut source)
    assert row(ident, headless(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))), people[0]) == ["David",]  #55 (line in Coconut source)
    assert singleton(Headless(), len).getColonnade[0].oneColonnadeHead == Headless()  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_columns)  #42 (line in Coconut source)


def test_classes() -> None:  #59 (line in Coconut source)
    pairs = lmap(_coconut.operator.itemgetter((1)), person)  #60 (line in Coconut source)
    assert row(ident, pairs, (0, people[0])) == ["David", "63"]  #61 (line in Coconut source)
    lengths = fmap(len, person)  #62 (line in Coconut source)
    assert header(ident, lengths) == [4, 3] and row(ident, lengths, people[0]) == [5, 2]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_classes)  #59 (line in Coconut source)


def test_rows() -> None:  #66 (line in Coconut source)
    noted = (lambda cell: tell([cell,]).__fmap__(const([len(cell),])))  #67 (line in Coconut source)
    assert rowMonoidal(person, (lambda cell: [cell,]), people[0]) == ["David", "63"]  #68 (line in Coconut source)
    assert rowMonoidalHeader(person, (lambda h, cell: [(h, cell),]), people[1]) == [  #69 (line in Coconut source)
        (Headed("Name"), "Ava"), (Headed("Age"), "34")]  #70 (line in Coconut source)
    assert runWriter(rowMonadic(person, noted, people[0])) == ([5, 2], ["David", "63"])  #72 (line in Coconut source)
    assert runWriter(rowMonadic_(person, noted, people[0]))[1] == ["David", "63"]  #73 (line in Coconut source)
    assert runWriter(rowMonadicWith([0,], (_coconut.operator.add), person, noted, people[0]))[0] == [0, 5, 2]  #74 (line in Coconut source)
    assert runWriter(headerMonadic(person, noted)) == ([4, 3], ["Name", "Age"])  #75 (line in Coconut source)
    assert runWriter(headerMonadicGeneral_(person, noted))[1] == ["Name", "Age"]  #76 (line in Coconut source)
    assert runWriter(bothMonadic_(person, (lambda h, cell: tell([h + cell,])), people[0]))[1] == [  #77 (line in Coconut source)
        "NameDavid", "Age63"]  #78 (line in Coconut source)
    assert headerMonoidalGeneral(person, (lambda h: [h,])) == ["Name", "Age"]  #80 (line in Coconut source)
    assert headerMonoidalFull(toHeadless(person), (lambda h: [h,])) == [Headless(), Headless()]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rows)  #66 (line in Coconut source)


def test_caps() -> None:  #84 (line in Coconut source)
    capped = mconcat([cap("Person", person), cap("A long header", ages)])  #85 (line in Coconut source)
    assert asciiCapped(capped, people) == _drawn(  #86 (line in Coconut source)
        "+-------------+---------------+",  #87 (line in Coconut source)
        "| Person      | A long header |",  #88 (line in Coconut source)
        "+-------+-----+---------------+",  #89 (line in Coconut source)
        "| Name  | Age | Age           |",  #90 (line in Coconut source)
        "+-------+-----+---------------+",  #91 (line in Coconut source)
        "| David | 63  | 63            |",  #92 (line in Coconut source)
        "| Ava   | 34  | 34            |",  #93 (line in Coconut source)
        "+-------+-----+---------------+")  #94 (line in Coconut source)
    assert header(ident, discard(capped)) == ["Name", "Age", "Age"]  #96 (line in Coconut source)
    assert header(ident, endow(lambda x, y: f"{x} {y}", recap("X", capped))) == [  #97 (line in Coconut source)
        "X Person Name", "X Person Age", "X A long header Age"]  #98 (line in Coconut source)
    assert row(ident, discard(fmap(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), capped)), people[1]) == ["AVA", "34", "34"]  #100 (line in Coconut source)
    assert raised(lambda: mconcat([capped, recap("X", capped)])) is not None  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_caps)  #84 (line in Coconut source)


def test_annotations() -> None:  #104 (line in Coconut source)
    capped = recap("All", mconcat([cap("Person", person), cap("A", ages)]))  #105 (line in Coconut source)
    annotated = annotate(capped)  #106 (line in Coconut source)
    assert size(annotated) == Just(3)  #107 (line in Coconut source)
    cells = (lambda n, content: [(n, content),])  #108 (line in Coconut source)
    assert headersMonoidal(None, [(cells, (lambda level: [level,])),], annotated) == [  #109 (line in Coconut source)
        [(Just(3), "All"),],  #110 (line in Coconut source)
        [(Just(2), "Person"), (Just(1), "A")],  #111 (line in Coconut source)
        [(Just(1), "Name"), (Just(1), "Age"), (Just(1), "Age")]]  #112 (line in Coconut source)
    numbered = headersMonoidal(  #114 (line in Coconut source)
        ([1, 2, 3], (lambda n, level: [(n, len(level)),])), [(cells, ident),], annotated)  #115 (line in Coconut source)
    assert numbered == [(1, 1), (2, 2), (3, 3)]  #117 (line in Coconut source)
    finely = annotateFinely((_coconut.operator.add), ident, len, people, capped)  #118 (line in Coconut source)
    assert size(finely) == Just(5 + 3 + 3)  #119 (line in Coconut source)
    assert header(ident, uncapAnnotated(finely)) == ["Name", "Age", "Age"]  #120 (line in Coconut source)
    sized = sizeColumns(len, people, person)  #121 (line in Coconut source)
    assert [_size_of(column.oneColonnadeHead) for column in sized.getColonnade] == [  #122 (line in Coconut source)
        Just(5), Just(3)]  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_annotations)  #104 (line in Coconut source)
