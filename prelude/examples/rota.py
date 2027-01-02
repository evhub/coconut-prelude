#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dba68cd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/rota.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A café's rota for a week (Data.SBV): who works when, with as few shifts as possible
that somebody would rather not have, and then as fairly as possible. If there's no such
rota, it says which of the rules can't all be kept.

    python -m prelude.examples.rota people.txt

Each line has somebody's name, how many shifts they can have at most, and the days or
shifts when they can't work (`!sat`), or would rather not (`?mon-early`):

    Ana 4 !sat !sun ?mon-early
    Ben 3 ?fri-late

Two people are needed for every shift, and nobody has a late shift before an early one.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #19 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #19 (line in Coconut source)
from prelude.Data.SBV import constrain  #20 (line in Coconut source)
from prelude.Data.SBV import free  #20 (line in Coconut source)
from prelude.Data.SBV import getModelValue  #20 (line in Coconut source)
from prelude.Data.SBV import ite  #20 (line in Coconut source)
from prelude.Data.SBV import Lexicographic  #20 (line in Coconut source)
from prelude.Data.SBV import literal  #20 (line in Coconut source)
from prelude.Data.SBV import minimize  #20 (line in Coconut source)
from prelude.Data.SBV import namedConstraint  #20 (line in Coconut source)
from prelude.Data.SBV import optimize  #20 (line in Coconut source)
from prelude.Data.SBV import OptimizeResult  #20 (line in Coconut source)
from prelude.Data.SBV import runSMT  #20 (line in Coconut source)
from prelude.Data.SBV import SBool  #20 (line in Coconut source)
from prelude.Data.SBV import sBool  #20 (line in Coconut source)
from prelude.Data.SBV import SInteger  #20 (line in Coconut source)
from prelude.Data.SBV import sNot  #20 (line in Coconut source)
from prelude.Data.SBV import sOr  #20 (line in Coconut source)
from prelude.Data.SBV import Symbolic  #20 (line in Coconut source)
from prelude.Data.SBV.Control import checkSat  #39 (line in Coconut source)
from prelude.Data.SBV.Control import getUnsatCore  #39 (line in Coconut source)
from prelude.Data.SBV.Control import query  #39 (line in Coconut source)
from prelude.Data.SBV.Control import Unsat  #39 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #40 (line in Coconut source)
from prelude.System.Environment import getArgs  #41 (line in Coconut source)
from prelude.System.Environment import getProgName  #41 (line in Coconut source)
from prelude.System.Exit import die  #42 (line in Coconut source)

_TIMES = ("early", "late")  #44 (line in Coconut source)
_DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")  #45 (line in Coconut source)
_SHIFTS = tuple((f"{day}-{time}" for day in _DAYS for time in _TIMES))  #46 (line in Coconut source)
_NEEDED = 2  #47 (line in Coconut source)

class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("most", 'int'), ("cannot", '_coconut.typing.Sequence[str]'), ("ratherNot", '_coconut.typing.Sequence[str]')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('name', 'most', 'cannot', 'ratherNot')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        name: str  #49 (line in Coconut source)
        most: int  #49 (line in Coconut source)
        cannot: _coconut.typing.Sequence[str]  #49 (line in Coconut source)
        ratherNot: _coconut.typing.Sequence[str]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, most, cannot, ratherNot,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'most', 'cannot', 'ratherNot'))  #49 (line in Coconut source)

#: whether somebody has a shift, by their name and the shift's
if TYPE_CHECKING:  #52 (line in Coconut source)
    Plan = _coconut.TypeAliasType("Plan", 'T.Mapping[(_coconut.typing.Tuple[str, str]), SBool]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    Plan = _coconut_type_alias('Plan', 'T.Mapping[(_coconut.typing.Tuple[str, str]), SBool]', _coconut.globals())  #52 (line in Coconut source)



def parse(text: str) -> _coconut.typing.Optional[_coconut.typing.Sequence[Person]]:  #55 (line in Coconut source)
    """The people in a text, or None if it isn't one of them."""  #56 (line in Coconut source)
    _coconut_where_people_0 = [_person(line.split()) for line in text.splitlines() if line.strip()]  #58 (line in Coconut source)


    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Person]  #57 (line in Coconut source)
    return None if None in _coconut_where_people_0 else T.cast(_coconut.Annotated['_coconut.typing.Sequence[Person]', _coconut_type_expr_0], _coconut_where_people_0)  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #55 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def _person(words: T.List[str]) -> _coconut.typing.Optional[Person]:  #61 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #63 (line in Coconut source)
        _coconut_case_item_0 = words  #63 (line in Coconut source)
        if _coconut.bool():  #63 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #63 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #63 (line in Coconut source)
            name = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
            most = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
            wishes = _coconut.list(_coconut_case_item_0)[2:]  #65 (line in Coconut source)
            if most.isdecimal() and all(map(_is_wish, wishes)):  #65 (line in Coconut source)
                return Person(  #66 (line in Coconut source)
                    name,  #67 (line in Coconut source)
                    int(most),  #68 (line in Coconut source)
                    [x[1:] for x in wishes if x[0] == "!"],  #69 (line in Coconut source)
                    [x[1:] for x in wishes if x[0] == "?"])  #70 (line in Coconut source)
        return None  #72 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_match_params('1 words', {"words": 'T.List[str]', "return": '_coconut.typing.Optional[Person]'})  #61 (line in Coconut source)
    def _person(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) >= 2):  #63 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0[0]  #63 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_temp_0[1]  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_temp_0)[2:]  #63 (line in Coconut source)
                    _coconut_match_set_name_wishes = _coconut_match_temp_1  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                name = _coconut_match_set_name_name  #63 (line in Coconut source)
                most = _coconut_match_set_name_most  #63 (line in Coconut source)
                wishes = _coconut_match_set_name_wishes  #63 (line in Coconut source)
                if most.isdecimal() and all(map(_is_wish, wishes)):  #65 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #63 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name, most] + wishes, if most.isdecimal() and all(map(_is_wish, wishes)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

                    return Person(  #66 (line in Coconut source)
                        name,  #67 (line in Coconut source)
                        int(most),  #68 (line in Coconut source)
                        [x[1:] for x in wishes if x[0] == "!"],  #69 (line in Coconut source)
                        [x[1:] for x in wishes if x[0] == "?"])  #70 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)

                return None  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _person', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




def _is_wish(word: str) -> bool:  #75 (line in Coconut source)
    return word[0] in "!?" and word[1:] in (*_DAYS, *_SHIFTS)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_wish)  #75 (line in Coconut source)


def _at(plan: Plan, name: str, when: str) -> T.List[SBool]:  #78 (line in Coconut source)
    """Whether somebody has each of a day's shifts, or one that's named."""  #79 (line in Coconut source)
    return [x for (who, shift), x in plan.items() if who == name and shift.startswith(when)]  #80 (line in Coconut source)


# What's true of a rota:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #78 (line in Coconut source)


@do  #86 (line in Coconut source)
@_coconut_lazy_annotated  #87 (line in Coconut source)
async def planned(people: _coconut.typing.Sequence[Person]) -> Symbolic[Plan]:  #87 (line in Coconut source)
    keys = [(person.name, shift) for person in people for shift in _SHIFTS]  #88 (line in Coconut source)
    found = await mapM(lambda key: sBool(" ".join(key)), keys)  #89 (line in Coconut source)
    return pure(dict(zip(keys, found)))  #90 (line in Coconut source)



def rules(people: _coconut.typing.Sequence[Person], plan: Plan) -> T.List[(_coconut.typing.Tuple[str, SBool])]:  #93 (line in Coconut source)
    return [*((f"{shift} needs {_NEEDED} people", _how_many(  #95 (line in Coconut source)
                (plan[person.name, shift] for person in people)  #96 (line in Coconut source)
            ) >= _NEEDED)  #97 (line in Coconut source)
            for shift in _SHIFTS), *(  #98 (line in Coconut source)
            (f"{name}'s limit is {most}", _how_many(_at(plan, name, "")) <= most)  #101 (line in Coconut source)
            for name, most, _, _ in people), *(  #102 (line in Coconut source)
            (f"{person.name} can't work on {when}", sNot(sOr(_at(plan, person.name, when))))  #105 (line in Coconut source)
            for person in people  #106 (line in Coconut source)
            for when in person.cannot), *(  #107 (line in Coconut source)
            (f"{person.name} can't have {late} and then {early}", sNot(  #110 (line in Coconut source)
                plan[person.name, late] & plan[person.name, early]))  #111 (line in Coconut source)
            for person in people  #113 (line in Coconut source)
            for late, early in groupsof(2, _SHIFTS[1:-1]))]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules)  #93 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _how_many(conditions: _coconut.typing.Iterable[SBool]) -> SInteger:  #119 (line in Coconut source)
    return _coconut_tail_call_of(sum)((ite(x, literal(1), literal(0)) for x in conditions), literal(0))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_how_many)  #119 (line in Coconut source)


def fair(  #123 (line in Coconut source)
    people: _coconut.typing.Sequence[Person],  #124 (line in Coconut source)
    plan: Plan,  #125 (line in Coconut source)
    least: SInteger,  #126 (line in Coconut source)
    most: SInteger  #127 (line in Coconut source)
    ) -> T.List[SBool]:  #128 (line in Coconut source)
    """That everybody has at least and at most so many shifts."""  #129 (line in Coconut source)
    return [  #130 (line in Coconut source)
        bound  #131 (line in Coconut source)
        for person in people  #132 (line in Coconut source)
        for shifts in [_how_many(_at(plan, person.name, "")),]  #133 (line in Coconut source)
        for bound in (least <= shifts, shifts <= most)]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fair)  #123 (line in Coconut source)


@do  #138 (line in Coconut source)
@_coconut_lazy_annotated  #139 (line in Coconut source)
async def best(people: _coconut.typing.Sequence[Person]) -> Symbolic[Unit]:  #139 (line in Coconut source)
    """The fewest shifts that somebody would rather not have, and then the fairest rota."""  #140 (line in Coconut source)
    plan = await planned(people)  #141 (line in Coconut source)
    least = await free(int, "least")  #142 (line in Coconut source)
    most = await free(int, "most")  #143 (line in Coconut source)
    await mapM_(constrain, [  #144 (line in Coconut source)
        *map(_coconut.operator.itemgetter((1)), rules(people, plan)), *fair(people, plan, least, most)])  #145 (line in Coconut source)
    await minimize("unwanted", _how_many(  #147 (line in Coconut source)
        (x for person in people for when in person.ratherNot  #148 (line in Coconut source)
        for x in _at(plan, person.name, when))))  #149 (line in Coconut source)
    return minimize("difference", most - least)  #151 (line in Coconut source)



@do  #154 (line in Coconut source)
@_coconut_lazy_annotated  #155 (line in Coconut source)
async def conflict(people: _coconut.typing.Sequence[Person]) -> Symbolic[T.List[str]]:  #155 (line in Coconut source)
    """Rules that can't all be kept, if there are any."""  #156 (line in Coconut source)
    plan = await planned(people)  #157 (line in Coconut source)
    await mapM_(lambda rule: namedConstraint(*rule), rules(people, plan))  #158 (line in Coconut source)
    answer = await query(checkSat)  #159 (line in Coconut source)
    return query(getUnsatCore) if answer == Unsat() else pure([])  #160 (line in Coconut source)


# Showing it:



def shown(people: _coconut.typing.Sequence[Person], found: OptimizeResult) -> str:  #166 (line in Coconut source)
    """A rota, with a line for each day."""  #167 (line in Coconut source)
    value = lambda name: fromMaybe(0, getModelValue(name, found))  #168 (line in Coconut source)
    working = lambda shift: [p.name for p in people if value(f"{p.name} {shift}")]  #169 (line in Coconut source)
    width = max((len(", ".join(working(shift))) for shift in _SHIFTS))  #170 (line in Coconut source)
    lines = [  #171 (line in Coconut source)
        f"{day}   {names[0]:{width}}   {names[1]}".rstrip()  #172 (line in Coconut source)
        for day in _DAYS  #173 (line in Coconut source)
        for names in [[", ".join(working(f"{day}-{time}")) for time in _TIMES],]]  #174 (line in Coconut source)
    unwanted = value("unwanted")  #176 (line in Coconut source)
    return "\n".join([  #177 (line in Coconut source)
        f"      {_TIMES[0]:{width}}   {_TIMES[1]}",  #178 (line in Coconut source)
        *lines,  #179 (line in Coconut source)
        "",  #180 (line in Coconut source)
        "Nobody has a shift that they'd rather not have." if unwanted == 0  #181 (line in Coconut source)
        else f"Shifts that somebody would rather not have: {unwanted}",  #182 (line in Coconut source)
        ""])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #166 (line in Coconut source)


@do  #187 (line in Coconut source)
@_coconut_lazy_annotated  #188 (line in Coconut source)
async def report(people: _coconut.typing.Sequence[Person]) -> IO[str]:  #188 (line in Coconut source)
    broken = await runSMT(conflict(people))  #189 (line in Coconut source)
    return pure("".join([  #190 (line in Coconut source)
        "There's no such rota, because these can't all be true:\n\n",  #191 (line in Coconut source)
        *(f"  {rule}\n" for rule in broken)  #192 (line in Coconut source)
        ])) if broken else optimize(Lexicographic(), best(people)).__fmap__(_coconut_partial(shown, people))  #193 (line in Coconut source)



@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def main() -> IO[Unit]:  #197 (line in Coconut source)
    args = await getArgs  #198 (line in Coconut source)
    name = await getProgName  #199 (line in Coconut source)
    path = await (pure(args[0]) if len(args) == 1 else die(f"usage: {name} people.txt"))  #200 (line in Coconut source)
    people = parse(await readFile(path))  #201 (line in Coconut source)
    return putStr(await report(people)) if people else (  #202 (line in Coconut source)
        die(  #203 (line in Coconut source)
            "each line has a name, a number of shifts, and wishes like !sat or ?mon-early"))  #204 (line in Coconut source)



if __name__ == "__main__":  #209 (line in Coconut source)
    unIO(main())  #210 (line in Coconut source)

__all__ = [  #212 (line in Coconut source)
    "best",  #213 (line in Coconut source)
    "conflict",  #214 (line in Coconut source)
    "fair",  #215 (line in Coconut source)
    "main",  #216 (line in Coconut source)
    "parse",  #217 (line in Coconut source)
    "Person",  #218 (line in Coconut source)
    "Plan",  #219 (line in Coconut source)
    "planned",  #220 (line in Coconut source)
    "report",  #221 (line in Coconut source)
    "rules",  #222 (line in Coconut source)
    "shown"]  #223 (line in Coconut source)
