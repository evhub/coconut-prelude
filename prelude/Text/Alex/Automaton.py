#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf31bce0a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Alex/Automaton.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Alex.Automaton: turns the patterns of some rules into one machine with as
few states as possible, which reads a character at a time. A state is at first
the set of the places that the patterns could have come to, each of which is a
set of characters in one of them, or its end.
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



from bisect import bisect_right  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import CharSet  #12 (line in Coconut source)
from prelude.Text.Alex.Syntax import Alt  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Ch  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Eps  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Pattern  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Plus  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Ques  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import RExp  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import RightContextCode  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import RightContextRExp  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Seq  #13 (line in Coconut source)
from prelude.Text.Alex.Syntax import Star  #13 (line in Coconut source)


class Accept(_coconut.NamedTuple("Accept", [("rule", 'int'), ("before", 'Maybe[CharSet]'), ("ahead", '_coconut.typing.Optional[int]'), ("test", '_coconut.typing.Optional[str]')])):  #28 (line in Coconut source)
    """
    data Accept a = Acc {accPrio :: Int, accAction :: Maybe a, accLeftCtx :: Maybe CharSet, accRightCtx :: RightContext SNum}
    -- that a rule's pattern has been matched, if what's before it is one of
    --  some characters, and if what comes next gets from the state ahead to
    --  one that accepts, or passes a test
    """  #39 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('rule', 'before', 'ahead', 'test')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        rule: int  #28 (line in Coconut source)
        before: Maybe[CharSet]  #28 (line in Coconut source)
        ahead: _coconut.typing.Optional[int]  #28 (line in Coconut source)
        test: _coconut.typing.Optional[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule, before, ahead, test,) = _coconut.data_field_getters(4)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls,  #28 (line in Coconut source)
        rule: int,  #29 (line in Coconut source)
        before: Maybe[CharSet],  #30 (line in Coconut source)
        ahead: _coconut.typing.Optional[int]=None,  #31 (line in Coconut source)
        test: _coconut.typing.Optional[str]=None):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rule, before, ahead, test))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #28 (line in Coconut source)
        _field_defaults = {"ahead": __new__.__defaults__[0], "test": __new__.__defaults__[1]}  #28 (line in Coconut source)

    def conditional(self) -> bool:  #41 (line in Coconut source)
        """Does it depend on what's around it?"""  #42 (line in Coconut source)
        return self.before != nothing or self.ahead is not None or self.test is not None  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule', 'before', 'ahead', 'test'))  #43 (line in Coconut source)

class State(_coconut.NamedTuple("State", [("accepts", '_coconut.typing.Sequence[Accept]'), ("steps", 'T.Mapping[int, int]')])):  #46 (line in Coconut source)
    """
    data State s a = State {state_acc :: [Accept a], state_out :: IntMap s}
    -- the rules that could end here, the first one first, and the next state
    --  for each class of characters
    """  #51 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('accepts', 'steps')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        accepts: _coconut.typing.Sequence[Accept]  #46 (line in Coconut source)
        steps: T.Mapping[int, int]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accepts, steps,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accepts', 'steps'))  #46 (line in Coconut source)

class DFA(_coconut.NamedTuple("DFA", [("starts", 'T.Mapping[str, int]'), ("states", '_coconut.typing.Sequence[State]'), ("bounds", '_coconut.typing.Sequence[int]'), ("classes", '_coconut.typing.Sequence[int]')])):  #54 (line in Coconut source)
    """
    data DFA s a = DFA {dfa_start_states :: [s], dfa_states :: Map s (State s a)}
    -- with a start for each start code. Characters that every pattern treats
    --  in the same way are a class: that of those from bounds[i] is classes[i]
    """  #64 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('starts', 'states', 'bounds', 'classes')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        starts: T.Mapping[str, int]  #54 (line in Coconut source)
        states: _coconut.typing.Sequence[State]  #54 (line in Coconut source)
        bounds: _coconut.typing.Sequence[int]  #54 (line in Coconut source)
        classes: _coconut.typing.Sequence[int]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (starts, states, bounds, classes,) = _coconut.data_field_getters(4)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    def classOf(self, c: str) -> int:  #66 (line in Coconut source)
        """The class that a character is in."""  #67 (line in Coconut source)
        return self.classes[bisect_right(self.bounds, ord(c)) - 1]  #68 (line in Coconut source)


    # Places:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('starts', 'states', 'bounds', 'classes'))  #68 (line in Coconut source)

class _Places(_coconut.NamedTuple("_Places", [("count", 'int'), ("empty", 'bool'), ("first", 'frozenset[int]'), ("last", 'frozenset[int]'), ("chars", 'T.Mapping[int, CharSet]'), ("after", '_coconut.typing.Sequence[((_coconut.typing.Tuple[frozenset[int], frozenset[int]]))]')])):  #74 (line in Coconut source)
    """
    What part of a pattern is made of: the number that the next place gets, if
    it can be of no characters, where it can begin and end, the characters of
    each place, and which places can come after which.
    """  #86 (line in Coconut source)


    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('count', 'empty', 'first', 'last', 'chars', 'after')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        count: int  #74 (line in Coconut source)
        empty: bool  #74 (line in Coconut source)
        first: frozenset[int]  #74 (line in Coconut source)
        last: frozenset[int]  #74 (line in Coconut source)
        chars: T.Mapping[int, CharSet]  #74 (line in Coconut source)
        after: _coconut.typing.Sequence[((_coconut.typing.Tuple[frozenset[int], frozenset[int]]))]  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count, empty, first, last, chars, after,) = _coconut.data_field_getters(6)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count', 'empty', 'first', 'last', 'chars', 'after'))  #74 (line in Coconut source)

_none: frozenset[int] = _coconut.frozenset()  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _places(pattern: RExp, n: int) -> _Places:  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(pattern, _coconut.unhandled_data_type(Eps, 0)[0] or Eps) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Ch, 1)[0] or Ch) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Seq, 2)[0] or Seq) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Alt, 2)[0] or Alt) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Star, 1)[0] or Star) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Plus, 1)[0] or Plus) or _coconut.isinstance(pattern, _coconut.unhandled_data_type(Ques, 1)[0] or Ques):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(pattern)  #92 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Eps, 'Eps', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Ch, 'Ch', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Alt, 'Alt', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Star, 'Star', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Plus, 'Plus', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Ques, 'Ques', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Eps, _coconut.typing.cast(Eps, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #94 (line in Coconut source)
        if _coconut.is_instance(pattern, _coconut_case_instance_0):  #94 (line in Coconut source)
            return _Places(n, True, _none, _none, {}, [])  #94 (line in Coconut source)
        if _coconut.isinstance(pattern, Ch):  #95 (line in Coconut source)
            chars = _coconut.data_fields_tuple(_coconut.fields_of(Ch)(pattern))[0]  #95 (line in Coconut source)
            return _Places(n + 1, False, frozenset([n,]), frozenset([n,]), {n: chars}, [])  #96 (line in Coconut source)
        if _coconut.isinstance(pattern, Seq):  #97 (line in Coconut source)
            _coconut_case_one_0 = _coconut.data_fields_tuple(_coconut.fields_of(Seq)(pattern))[0]  #97 (line in Coconut source)
            _coconut_case_other_0 = _coconut.data_fields_tuple(_coconut.fields_of(Seq)(pattern))[1]  #97 (line in Coconut source)
            _coconut_where_a_0 = _places(_coconut_case_one_0, n)  #105 (line in Coconut source)
            _coconut_where_b_0 = _places(_coconut_case_other_0, _coconut_where_a_0.count)  #106 (line in Coconut source)
            return _Places(  #97 (line in Coconut source)
                _coconut_where_b_0.count,  #98 (line in Coconut source)
                _coconut_where_a_0.empty and _coconut_where_b_0.empty,  #99 (line in Coconut source)
                _coconut_where_a_0.first | _coconut_where_b_0.first if _coconut_where_a_0.empty else _coconut_where_a_0.first,  #100 (line in Coconut source)
                _coconut_where_a_0.last | _coconut_where_b_0.last if _coconut_where_b_0.empty else _coconut_where_b_0.last,  #101 (line in Coconut source)
                {**_coconut_where_a_0.chars, **_coconut_where_b_0.chars},  #102 (line in Coconut source)
                [*_coconut_where_a_0.after, *_coconut_where_b_0.after, (_coconut_where_a_0.last, _coconut_where_b_0.first)])  #103 (line in Coconut source)

        if _coconut.isinstance(pattern, Alt):  #107 (line in Coconut source)
            _coconut_case_one_1 = _coconut.data_fields_tuple(_coconut.fields_of(Alt)(pattern))[0]  #107 (line in Coconut source)
            _coconut_case_other_1 = _coconut.data_fields_tuple(_coconut.fields_of(Alt)(pattern))[1]  #107 (line in Coconut source)
            _coconut_where_a_1 = _places(_coconut_case_one_1, n)  #115 (line in Coconut source)
            _coconut_where_b_1 = _places(_coconut_case_other_1, _coconut_where_a_1.count)  #116 (line in Coconut source)
            return _Places(  #107 (line in Coconut source)
                _coconut_where_b_1.count,  #108 (line in Coconut source)
                _coconut_where_a_1.empty or _coconut_where_b_1.empty,  #109 (line in Coconut source)
                _coconut_where_a_1.first | _coconut_where_b_1.first,  #110 (line in Coconut source)
                _coconut_where_a_1.last | _coconut_where_b_1.last,  #111 (line in Coconut source)
                {**_coconut_where_a_1.chars, **_coconut_where_b_1.chars},  #112 (line in Coconut source)
                [*_coconut_where_a_1.after, *_coconut_where_b_1.after])  #113 (line in Coconut source)

        if _coconut.isinstance(pattern, Star):  #117 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(Star)(pattern))[0]  #117 (line in Coconut source)
            return _again(_places(_coconut_case_p_0, n))._replace(empty=True)  #117 (line in Coconut source)
        if _coconut.isinstance(pattern, Plus):  #118 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(Plus)(pattern))[0]  #118 (line in Coconut source)
            return _again(_places(_coconut_case_p_1, n))  #118 (line in Coconut source)
        if _coconut.isinstance(pattern, Ques):  #119 (line in Coconut source)
            _coconut_case_p_2 = _coconut.data_fields_tuple(_coconut.fields_of(Ques)(pattern))[0]  #119 (line in Coconut source)
            return _places(_coconut_case_p_2, n)._replace(empty=True)  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 pattern, n', {"pattern": 'RExp', "n": 'int', "return": '_Places'})  #92 (line in Coconut source)
    def _places(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Eps if TYPE_CHECKING or _coconut_type(Eps) is _coconut_type else _coconut_checkable(Eps)):  #94 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Eps, 'Eps', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #94 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #94 (line in Coconut source)
                        _coconut_match_check_0 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Eps, 'Eps', 0, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                n = _coconut_match_set_name_n  #94 (line in Coconut source)

                return _Places(n, True, _none, _none, {}, [])  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Ch if TYPE_CHECKING or _coconut_type(Ch) is _coconut_type else _coconut_checkable(Ch)):  #95 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Ch, 'Ch', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #95 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_chars = _coconut_match_temp_5[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #95 (line in Coconut source)
                        _coconut_match_check_0 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Ch, 'Ch', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #95 (line in Coconut source)
                n = _coconut_match_set_name_n  #95 (line in Coconut source)

                return _Places(n + 1, False, frozenset([n,]), frozenset([n,]), {n: chars}, [])  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Seq if TYPE_CHECKING or _coconut_type(Seq) is _coconut_type else _coconut_checkable(Seq)):  #97 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_7  #97 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_8[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_8[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Seq, 'Seq', 2, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                one = _coconut_match_set_name_one  #97 (line in Coconut source)
                other = _coconut_match_set_name_other  #97 (line in Coconut source)
                n = _coconut_match_set_name_n  #97 (line in Coconut source)

                _coconut_where_a_0 = _places(one, n)  #105 (line in Coconut source)
                _coconut_where_b_0 = _places(other, _coconut_where_a_0.count)  #106 (line in Coconut source)
                return _Places(  #97 (line in Coconut source)
                    _coconut_where_b_0.count,  #98 (line in Coconut source)
                    _coconut_where_a_0.empty and _coconut_where_b_0.empty,  #99 (line in Coconut source)
                    _coconut_where_a_0.first | _coconut_where_b_0.first if _coconut_where_a_0.empty else _coconut_where_a_0.first,  #100 (line in Coconut source)
                    _coconut_where_a_0.last | _coconut_where_b_0.last if _coconut_where_b_0.empty else _coconut_where_b_0.last,  #101 (line in Coconut source)
                    {**_coconut_where_a_0.chars, **_coconut_where_b_0.chars},  #102 (line in Coconut source)
                    [*_coconut_where_a_0.after, *_coconut_where_b_0.after, (_coconut_where_a_0.last, _coconut_where_b_0.first)])  #103 (line in Coconut source)


        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Alt if TYPE_CHECKING or _coconut_type(Alt) is _coconut_type else _coconut_checkable(Alt)):  #107 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Alt, 'Alt', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #107 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_11[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_11[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #107 (line in Coconut source)
                        _coconut_match_check_0 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Alt, 'Alt', 2, ())  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                one = _coconut_match_set_name_one  #107 (line in Coconut source)
                other = _coconut_match_set_name_other  #107 (line in Coconut source)
                n = _coconut_match_set_name_n  #107 (line in Coconut source)

                _coconut_where_a_1 = _places(one, n)  #115 (line in Coconut source)
                _coconut_where_b_1 = _places(other, _coconut_where_a_1.count)  #116 (line in Coconut source)
                return _Places(  #107 (line in Coconut source)
                    _coconut_where_b_1.count,  #108 (line in Coconut source)
                    _coconut_where_a_1.empty or _coconut_where_b_1.empty,  #109 (line in Coconut source)
                    _coconut_where_a_1.first | _coconut_where_b_1.first,  #110 (line in Coconut source)
                    _coconut_where_a_1.last | _coconut_where_b_1.last,  #111 (line in Coconut source)
                    {**_coconut_where_a_1.chars, **_coconut_where_b_1.chars},  #112 (line in Coconut source)
                    [*_coconut_where_a_1.after, *_coconut_where_b_1.after])  #113 (line in Coconut source)


        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Star if TYPE_CHECKING or _coconut_type(Star) is _coconut_type else _coconut_checkable(Star)):  #117 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Star, 'Star', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13  #117 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #117 (line in Coconut source)
                        _coconut_match_check_0 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Star, 'Star', 1, ())  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                p = _coconut_match_set_name_p  #117 (line in Coconut source)
                n = _coconut_match_set_name_n  #117 (line in Coconut source)

                return _coconut_tail_call_of(_again(_places(p, n))._replace)(empty=True)  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Plus if TYPE_CHECKING or _coconut_type(Plus) is _coconut_type else _coconut_checkable(Plus)):  #118 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Plus, 'Plus', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_16  #118 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_17[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Plus, 'Plus', 1, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                p = _coconut_match_set_name_p  #118 (line in Coconut source)
                n = _coconut_match_set_name_n  #118 (line in Coconut source)

                return _coconut_tail_call_of(_again)(_places(p, n))  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Ques if TYPE_CHECKING or _coconut_type(Ques) is _coconut_type else _coconut_checkable(Ques)):  #119 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Ques, 'Ques', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_19  #119 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_20[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Ques, 'Ques', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                p = _coconut_match_set_name_p  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)

                return _coconut_tail_call_of(_places(p, n)._replace)(empty=True)  #119 (line in Coconut source)



        if not _coconut_match_check_0:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _places', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #92 (line in Coconut source)




@_coconut_tco  #122 (line in Coconut source)
def _again(a: _Places) -> _Places:  #122 (line in Coconut source)
    return _coconut_tail_call_of(a._replace)(after=[*a.after, (a.last, a.first)])  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_again)  #122 (line in Coconut source)


class _Rule(_coconut.NamedTuple("_Rule", [("places", '_Places'), ("start", 'frozenset[int]'), ("end", 'int')])):  #125 (line in Coconut source)
    """A pattern's places, and one more, for its end."""  #126 (line in Coconut source)


    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('places', 'start', 'end')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        places: _Places  #125 (line in Coconut source)
        start: frozenset[int]  #125 (line in Coconut source)
        end: int  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (places, start, end,) = _coconut.data_field_getters(3)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('places', 'start', 'end'))  #125 (line in Coconut source)

def _numbered(before: _coconut.typing.Optional[_Rule], pattern: RExp) -> _Rule:  #129 (line in Coconut source)
    """The places of a pattern, whose numbers go on from those of the one before it."""  #130 (line in Coconut source)
    _coconut_where_places_0 = _places(pattern, 0 if before is None else before.places.count)  #138 (line in Coconut source)
    _coconut_where_end_0 = _coconut_where_places_0.count  #139 (line in Coconut source)


    return _Rule(  #131 (line in Coconut source)
        _coconut_where_places_0._replace(  #132 (line in Coconut source)
            count=_coconut_where_end_0 + 1, after=[*_coconut_where_places_0.after, (_coconut_where_places_0.last, frozenset([_coconut_where_end_0,]))]),  #133 (line in Coconut source)
        _coconut_where_places_0.first | {_coconut_where_end_0} if _coconut_where_places_0.empty else _coconut_where_places_0.first, _coconut_where_end_0)  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #129 (line in Coconut source)


def _rules_of(patterns: _coconut.typing.Iterable[RExp]) -> _coconut.typing.Sequence[_Rule]:  #142 (line in Coconut source)
    return [r for r in scan(_numbered, patterns, None) if r is not None]  #143 (line in Coconut source)


# Characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules_of)  #142 (line in Coconut source)


def _classes(chars: T.Mapping[int, CharSet]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int], _coconut.typing.Sequence[frozenset[int]]]):  #149 (line in Coconut source)
    """
    The characters where something changes, the class of those from each of
    them, and the places that each class can go on from.
    """  #153 (line in Coconut source)
    _coconut_where_bounds_0 = sorted({0, *(  #155 (line in Coconut source)
        n for s in chars.values() for a, b in s.ranges for n in (a, b + 1))})  #156 (line in Coconut source)
    _coconut_where_changes_0 = collectby(_coconut.operator.itemgetter((0)), [  #158 (line in Coconut source)
        (n, (place, enters))  #159 (line in Coconut source)
        for place, s in chars.items()  #160 (line in Coconut source)
        for a, b in s.ranges  #161 (line in Coconut source)
        for n, enters in ((a, True), (b + 1, False))]  #162 (line in Coconut source)
        , value_func=_coconut.operator.itemgetter((1)))  #163 (line in Coconut source)
    _coconut_where_found_0 = [*scan(  #164 (line in Coconut source)
        lambda here, n: (  #165 (line in Coconut source)
            here.difference((p for p, enters in _coconut_where_changes_0.get(n, ()) if not enters))  #166 (line in Coconut source)
            | {p for p, enters in _coconut_where_changes_0.get(n, ()) if enters}),  #167 (line in Coconut source)
        _coconut_where_bounds_0,  #169 (line in Coconut source)
        _none),  #170 (line in Coconut source)
        ][1:]  #171 (line in Coconut source)
    _coconut_where_numbers_0 = {s: i for i, s in enumerate(dict.fromkeys(_coconut_where_found_0))}  #172 (line in Coconut source)


    # States:


    return _coconut_where_bounds_0, [_coconut_where_numbers_0[s] for s in _coconut_where_found_0], list(_coconut_where_numbers_0)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classes)  #149 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _explored(  #178 (line in Coconut source)
    found: T.Mapping[frozenset[int], T.Mapping[int, frozenset[int]]],  #179 (line in Coconut source)
    new: _coconut.typing.Iterable[frozenset[int]],  #180 (line in Coconut source)
    steps: _coconut.typing.Callable[[frozenset[int]], T.Mapping[int, frozenset[int]]]  #181 (line in Coconut source)
    ) -> T.Mapping[frozenset[int], T.Mapping[int, frozenset[int]]]:  #182 (line in Coconut source)
    """All of the states that there's a way to, with the next ones for each class."""  #183 (line in Coconut source)
    while True:  #178 (line in Coconut source)
        _coconut_where_here_0 = {s: steps(s) for s in new if s not in found}  #187 (line in Coconut source)


        if not _coconut_where_here_0:  #184 (line in Coconut source)
            return found  #184 (line in Coconut source)
        try:  #184 (line in Coconut source)
            _coconut_tre_check_0 = _explored is _coconut_recursive_func_0  #184 (line in Coconut source)
        except _coconut.NameError:  #184 (line in Coconut source)
            _coconut_tre_check_0 = False  #184 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #184 (line in Coconut source)
            (found, new, steps,) = ({**found, **_coconut_where_here_0},  #184 (line in Coconut source)
                [s for to in _coconut_where_here_0.values() for s in to.values()], steps,)  #185 (line in Coconut source)
            continue  #184 (line in Coconut source)
        else:  #184 (line in Coconut source)
            return _coconut_tail_call_of(_explored)({**found, **_coconut_where_here_0},  #184 (line in Coconut source)
                [s for to in _coconut_where_here_0.values() for s in to.values()], steps)  #185 (line in Coconut source)
        return None  #178 (line in Coconut source)

_coconut_recursive_func_0 = _explored  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explored)  #178 (line in Coconut source)


def _until_first(accepts: _coconut.typing.Sequence[Accept]) -> _coconut.typing.Sequence[Accept]:  #190 (line in Coconut source)
    """The ones that come after one that's always right are never used."""  #191 (line in Coconut source)
    return accepts[:next(  #192 (line in Coconut source)
        (i + 1 for i, a in enumerate(accepts) if not a.conditional()), len(accepts))]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_first)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def toDFA(rules: _coconut.typing.Sequence[Pattern], codes: _coconut.typing.Sequence[str]) -> DFA:  #197 (line in Coconut source)
    """
    scanner2dfa :: Encoding -> Scanner -> [StartCode] -> DFA SNum Code
    """  #200 (line in Coconut source)
    _coconut_where_ahead_0 = [  #213 (line in Coconut source)
        (i, r.after.pattern) for i, r in enumerate(rules)  #214 (line in Coconut source)
        if (isinstance)(r.after, RightContextRExp)]  #215 (line in Coconut source)
    _coconut_where_made_0 = _rules_of([*map(((lambda _coconut_obj: _coconut_obj.pattern) if TYPE_CHECKING else _coconut.operator.attrgetter("pattern")), rules), *(p for _, p in _coconut_where_ahead_0)])  #217 (line in Coconut source)
    _coconut_where_aheads_0 = {i: r.start for (i, _), r in zip(_coconut_where_ahead_0, _coconut_where_made_0[len(rules):])}  #218 (line in Coconut source)
    _coconut_where_bounds_1, _coconut_where_classes_0, _coconut_where_members_0 = _classes({  #219 (line in Coconut source)
        n: s for r in _coconut_where_made_0 for n, s in r.places.chars.items()})  #220 (line in Coconut source)
    _coconut_where_next_places_0 = collectby(_coconut.operator.itemgetter((0)),  #222 (line in Coconut source)
        [(p, to) for r in _coconut_where_made_0 for last, to in r.places.after for p in last],  #224 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)),  #225 (line in Coconut source)
        reduce_func=(_coconut.operator.or_))  #226 (line in Coconut source)

    def _coconut_where_steps_of_0(s: frozenset[int]) -> T.Mapping[int, frozenset[int]]:  #229 (line in Coconut source)
        return {c: frozenset((to for p in here for to in _coconut_where_next_places_0.get(p, ())))  #230 (line in Coconut source)
            for c, ps in enumerate(_coconut_where_members_0)  #231 (line in Coconut source)
            for here in [s & ps,]  #232 (line in Coconut source)
            if here}  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_steps_of_0, None, lambda: {"frozenset": lambda: frozenset, "int": lambda: int, "T": lambda: T})  #229 (line in Coconut source)


    _coconut_where_starts_0 = {  #236 (line in Coconut source)
        code: frozenset(  #237 (line in Coconut source)
            (p for r, one in zip(rules, _coconut_where_made_0)  #238 (line in Coconut source)
            if not r.startCodes or code in r.startCodes  #239 (line in Coconut source)
            for p in one.start))  #240 (line in Coconut source)
        for code in codes}  #242 (line in Coconut source)
    _coconut_where_states_0 = _explored({}, [*_coconut_where_starts_0.values(), *_coconut_where_aheads_0.values()], _coconut_where_steps_of_0)  #244 (line in Coconut source)
    _coconut_where_numbers_1 = {s: i for i, s in enumerate(_coconut_where_states_0)}  #245 (line in Coconut source)
    _coconut_where_accepts_0 = {**{  #246 (line in Coconut source)
            r.end: _accept(i, rules[i], _coconut_where_numbers_1, _coconut_where_aheads_0)  #248 (line in Coconut source)
            for i, r in enumerate(_coconut_where_made_0[:len(rules)])},  #249 (line in Coconut source)
        **{r.end: Accept(-1, nothing) for r in _coconut_where_made_0[len(rules):]}}  #251 (line in Coconut source)


    return _coconut_tail_call_of(_minimized)(DFA(  #201 (line in Coconut source)
        {code: _coconut_where_numbers_1[s] for code, s in _coconut_where_starts_0.items()}, [  #202 (line in Coconut source)
            State(  #204 (line in Coconut source)
                _until_first([_coconut_where_accepts_0[p] for p in sorted(s) if p in _coconut_where_accepts_0]),  #205 (line in Coconut source)
                {c: _coconut_where_numbers_1[to] for c, to in steps.items()})  #206 (line in Coconut source)
            for s, steps in _coconut_where_states_0.items()]  #208 (line in Coconut source)
        , _coconut_where_bounds_1, _coconut_where_classes_0))  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDFA)  #197 (line in Coconut source)


def _accept(  #255 (line in Coconut source)
    i: int,  #256 (line in Coconut source)
    rule: Pattern,  #257 (line in Coconut source)
    numbers: T.Mapping[frozenset[int], int],  #258 (line in Coconut source)
    aheads: T.Mapping[int, frozenset[int]]) -> Accept:  #259 (line in Coconut source)
    return Accept(  #260 (line in Coconut source)
        i,  #261 (line in Coconut source)
        rule.before,  #262 (line in Coconut source)
        numbers[aheads[i]] if i in aheads else None,  #263 (line in Coconut source)
        rule.after.name if (isinstance)(rule.after, RightContextCode) else None)  #264 (line in Coconut source)


# As few as possible:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accept)  #255 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _minimized(dfa: DFA) -> DFA:  #271 (line in Coconut source)
    """
    minimizeDFA :: Ord a => DFA OldSNum a -> DFA NewSNum a
    -- joins the states that can't be told apart by what comes after them
    """  #275 (line in Coconut source)
    _coconut_where_groups_0 = _refined(dfa.states, _grouped([tuple(s.accepts) for s in dfa.states]))  #289 (line in Coconut source)
    _coconut_where_one_of_0 = dict(zip(_coconut_where_groups_0, dfa.states))  #290 (line in Coconut source)
    _coconut_where_firsts_0 = [_coconut_where_one_of_0[g] for g in range(len(_coconut_where_one_of_0))]  #291 (line in Coconut source)


    return _coconut_tail_call_of(dfa._replace)(  #276 (line in Coconut source)
        starts={code: _coconut_where_groups_0[s] for code, s in dfa.starts.items()},  #277 (line in Coconut source)
        states=[  #278 (line in Coconut source)
            State([  #279 (line in Coconut source)
                    a._replace(ahead=None if a.ahead is None else _coconut_where_groups_0[a.ahead])  #281 (line in Coconut source)
                    for a in s.accepts],  #282 (line in Coconut source)
                {c: _coconut_where_groups_0[to] for c, to in s.steps.items()})  #284 (line in Coconut source)
            for s in _coconut_where_firsts_0])  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minimized)  #271 (line in Coconut source)


def _grouped(keys: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[int]:  #294 (line in Coconut source)
    """The same number for the same key, counting from 0."""  #295 (line in Coconut source)
    _coconut_where_numbers_2 = {k: i for i, k in enumerate(dict.fromkeys(keys))}  #297 (line in Coconut source)


    return [_coconut_where_numbers_2[k] for k in keys]  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #294 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _refined(states: _coconut.typing.Sequence[State], groups: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #300 (line in Coconut source)
    """Splits groups whose states go to different ones until there aren't any."""  #301 (line in Coconut source)
    while True:  #300 (line in Coconut source)
        _coconut_where_after_0 = _grouped([  #307 (line in Coconut source)
            (g, frozenset(((c, groups[to]) for c, to in s.steps.items())))  #308 (line in Coconut source)
            for s, g in zip(states, groups)])  #309 (line in Coconut source)


        if max(_coconut_where_after_0, default=0) == max(groups, default=0):  #304 (line in Coconut source)
            return groups  #304 (line in Coconut source)
        try:  #305 (line in Coconut source)
            _coconut_tre_check_0 = _refined is _coconut_recursive_func_1  #305 (line in Coconut source)
        except _coconut.NameError:  #305 (line in Coconut source)
            _coconut_tre_check_0 = False  #305 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #305 (line in Coconut source)
            (states, groups,) = (states, _coconut_where_after_0,)  #305 (line in Coconut source)
            continue  #305 (line in Coconut source)
        else:  #305 (line in Coconut source)
            return _coconut_tail_call_of(_refined)(states, _coconut_where_after_0)  #305 (line in Coconut source)
        return None  #300 (line in Coconut source)

_coconut_recursive_func_1 = _refined  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refined)  #300 (line in Coconut source)


__all__ = [  #313 (line in Coconut source)
    "Accept",  #314 (line in Coconut source)
    "DFA",  #315 (line in Coconut source)
    "State",  #316 (line in Coconut source)
    "toDFA"]  #317 (line in Coconut source)
