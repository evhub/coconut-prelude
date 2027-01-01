#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf97bd5e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Map/Ordered/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.Ordered (the ordered-containers package): maps that remember the
order that their keys were inserted in. Import it qualified:

    import prelude.Data.Map.Ordered as OMap
    from prelude.Data.Map import operator !, operator !?
    from prelude.Data.Map.Ordered import operator >|, operator <>|

    menu = OMap.fromList([("soup", 4), ("bread", 2)])
    menu >| ("tea", 1)                    # fromList [("soup",4),("bread",2),("tea",1)]
    menu >| ("soup", 5)                   # fromList [("bread",2),("soup",5)]
    OMap.snoc(menu, ("soup", 5))          # fromList [("soup",5),("bread",2)]
    menu ! "bread"                        # 2

As a Functor and so on, a map holds its values, in order; it iterates over its
pairs; and two maps with the same pairs in different orders are different.

Of Haskell's operators, those that Coconut can write are the same: the pipe is
on the side of the map whose order wins. The others are

    kv <| m         cons(kv, m)             a new key goes first; an old one stays where it is
    m |> kv         snoc(m, kv)             a new key goes last; an old one stays where it is
    m1 |/\\ m2       intersectionL(m1, m2)   m1's order and values
    m1 /\\| m2       intersectionR(m1, m2)   m2's order, with m1's values
    m1 \\\\ m2       difference(m1, m2)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

import prelude.Data.Map as _Map  #30 (line in Coconut source)

from prelude.base.classes import fmap  #32 (line in Coconut source)
from prelude.base.foldable import traverse  #33 (line in Coconut source)
from prelude.base.show import showParen  #34 (line in Coconut source)
from prelude.base.show import showsPrec  #34 (line in Coconut source)
from prelude.base.show import showString  #34 (line in Coconut source)
from prelude.base.types import error  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Nothing  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  #36 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  #36 (line in Coconut source)
from prelude.Data.Map.Util import BiasL  #37 (line in Coconut source)
from prelude.Data.Map.Util import BiasR  #37 (line in Coconut source)
from prelude.Data.Map.Util import Index  #37 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U7c_U3c  #38 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U3e_U7c  #38 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U7c_U3c_U3e  #38 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U3c_U3e_U7c  #38 (line in Coconut source)


# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_OMap(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #43 (line in Coconut source)
        __match_args__ = ('entries',)  #43 (line in Coconut source)
        def __new__(cls, entries: 'T.Any') -> 'OMap[_coconut.typing.Any, _coconut.typing.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def entries(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_OMap(_coconut.NamedTuple("OMap", [("entries", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
@derive_data_methods  #42 (line in Coconut source)
class OMap(_coconut_data_fields_OMap[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #43 (line in Coconut source)
    """
    data OMap k v
    -- made by fromList, singleton, or empty; its field is a frozendict, whose
    --  order is the map's
    """  #48 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('entries',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        entries: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __iter__(self) -> T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_V_0])]:  #50 (line in Coconut source)
        return iter(self.entries.items())  #50 (line in Coconut source)


    def __len__(self) -> int:  #52 (line in Coconut source)
        return len(self.entries)  #52 (line in Coconut source)


    def __bool__(self) -> bool:  #54 (line in Coconut source)
        return bool(self.entries)  #54 (line in Coconut source)


    def __getitem__(self, k: T.Any) -> T.Any:  #56 (line in Coconut source)
        return self.entries[k]  #56 (line in Coconut source)


    def __contains__(self, k: T.Any) -> bool:  #58 (line in Coconut source)
        return k in self.entries  #58 (line in Coconut source)


    def __at__(self, k: T.Any) -> _coconut_typevar_V_0:  #60 (line in Coconut source)
        _coconut_case_match_to_0 = lookup(k, self)  #61 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #62 (line in Coconut source)
            v = _coconut.unmatched  #62 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #62 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #62 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_0[0]  #62 (line in Coconut source)
                _coconut_case_match_check_0 = True  #62 (line in Coconut source)
        if _coconut_case_match_check_0:  #62 (line in Coconut source)
            v = _coconut_match_set_name_v  #62 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
            return v  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
                error("OMap.!: given key is not an element in the map")  #65 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #61 (line in Coconut source)
                    _coconut.match_already_handled()  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #61 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #61 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __atMaybe__(self, k: T.Any) -> Maybe[_coconut_typevar_V_0]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(k, self)  #67 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #69 (line in Coconut source)
        return ((isinstance)(other, OMap) and [*self,] == [*other,])  #70 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #73 (line in Coconut source)
        return not self == other  #73 (line in Coconut source)


    def __hash__(self) -> int:  #75 (line in Coconut source)
        return hash(tuple(assocs(self)))  #75 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #77 (line in Coconut source)
        return [*self,] < [*other,]  #77 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #79 (line in Coconut source)
        return [*self,] <= [*other,]  #79 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #81 (line in Coconut source)
        return [*self,] > [*other,]  #81 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #83 (line in Coconut source)
        return [*self,] >= [*other,]  #83 (line in Coconut source)


    def __repr__(self) -> str:  #85 (line in Coconut source)
        return f"fromList({assocs(self)!r})"  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, assocs(self)), (showString("fromList "), 0, False)))  #88 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> OMap[T.Any, T.Any]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #91 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_V_0]:  #93 (line in Coconut source)
        return [*self.entries.values(),]  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __fmap__(  #95 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_W_0]) -> OMap[_coconut_typevar_K_0, _coconut_typevar_W_0]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(OMap)(  #95 (line in Coconut source)
            _coconut_frozendict({k: func(v) for k, v in self}))  #96 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda new: (k, new), func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
        else:  #100 (line in Coconut source)
            @_coconut_tco  #100 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut.unmatched  #100 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut.unmatched  #100 (line in Coconut source)
                    k = _coconut.unmatched  #101 (line in Coconut source)
                    v = _coconut.unmatched  #101 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #100 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #100 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #100 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #100 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2[0]  #100 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_2[1]  #100 (line in Coconut source)
                if _coconut_match_kwargs:  #100 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
                k = _coconut_match_set_name_k  #100 (line in Coconut source)
                v = _coconut_match_set_name_v  #100 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda new: (k, new), func(v))  #101 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(fromList,  #102 (line in Coconut source)
            traverse(  #100 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(fmap(lambda new: (k, new), func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), assocs(self)))  #101 (line in Coconut source)

    # (for BiasL and BiasR)


    def _empty(self) -> T.Any:  #106 (line in Coconut source)
        return empty  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def _single(self, kv: T.Any) -> T.Any:  #108 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(kv)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __unionWithL__(self, func: T.Any, other: T.Any) -> T.Any:  #110 (line in Coconut source)
        return _coconut_tail_call_of(unionWithL)(  #110 (line in Coconut source)
            func, self, other)  #111 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __unionWithR__(self, func: T.Any, other: T.Any) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(unionWithR)(  #114 (line in Coconut source)
            func, self, other)  #115 (line in Coconut source)


    # Making maps:


    #: empty :: OMap k v

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #114 (line in Coconut source)

empty: OMap[T.Any, T.Any] = OMap(_coconut_frozendict())  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def singleton(kv: (_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])) -> OMap[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #126 (line in Coconut source)
    """
    singleton :: (k, v) -> OMap k v
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(_coconut_frozendict({kv[0]: kv[1]}))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #126 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_2, _coconut_typevar_V_2])]) -> OMap[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #133 (line in Coconut source)
    """
    fromList :: Ord k => [(k, v)] -> OMap k v
    -- a key that's there twice has its first place and its last value
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(frozendict(xs))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #133 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def cons(kv: (_coconut.typing.Tuple[_coconut_typevar_K_3, _coconut_typevar_V_3]), m: OMap[_coconut_typevar_K_3, _coconut_typevar_V_3]) -> OMap[_coconut_typevar_K_3, _coconut_typevar_V_3]:  #141 (line in Coconut source)
    """
    (<|) :: Ord k => (k, v) -> OMap k v -> OMap k v
    -- puts a new key first, and changes an old one's value where it is
    """  #145 (line in Coconut source)
    if kv[0] in m:  #146 (line in Coconut source)
        return _coconut_tail_call_of(snoc)(m, kv)  #146 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U7c_U3c))(kv, m)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #141 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def snoc(m: OMap[_coconut_typevar_K_4, _coconut_typevar_V_4], kv: (_coconut.typing.Tuple[_coconut_typevar_K_4, _coconut_typevar_V_4])) -> OMap[_coconut_typevar_K_4, _coconut_typevar_V_4]:  #149 (line in Coconut source)
    """
    (|>) :: Ord k => OMap k v -> (k, v) -> OMap k v
    -- puts a new key last, and changes an old one's value where it is
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(_coconut_frozendict({**m.entries, kv[0]: kv[1]}))  #154 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #149 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def unionWithL(  #160 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_K_5, _coconut_typevar_V_5, _coconut_typevar_V_5], _coconut_typevar_V_5],  #161 (line in Coconut source)
    m1: OMap[_coconut_typevar_K_5, _coconut_typevar_V_5],  #162 (line in Coconut source)
    m2: OMap[_coconut_typevar_K_5, _coconut_typevar_V_5]  #163 (line in Coconut source)
    ) -> OMap[_coconut_typevar_K_5, _coconut_typevar_V_5]:  #164 (line in Coconut source)
    """
    unionWithL :: Ord k => (k -> v -> v -> v) -> OMap k v -> OMap k v -> OMap k v
    -- where a key is in both, it has its place in the first
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(  #169 (line in Coconut source)
            _coconut_frozendict({**{k: func(k, v, m2[k]) if k in m2 else v for k, v in m1},  #171 (line in Coconut source)
            **difference(m2, m1).entries}))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithL)  #160 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def unionWithR(  #177 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_K_6, _coconut_typevar_V_6, _coconut_typevar_V_6], _coconut_typevar_V_6],  #178 (line in Coconut source)
    m1: OMap[_coconut_typevar_K_6, _coconut_typevar_V_6],  #179 (line in Coconut source)
    m2: OMap[_coconut_typevar_K_6, _coconut_typevar_V_6]  #180 (line in Coconut source)
    ) -> OMap[_coconut_typevar_K_6, _coconut_typevar_V_6]:  #181 (line in Coconut source)
    """
    unionWithR :: Ord k => (k -> v -> v -> v) -> OMap k v -> OMap k v -> OMap k v
    -- where a key is in both, it has its place in the second
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(  #186 (line in Coconut source)
            _coconut_frozendict({**difference(m1, m2).entries,  #188 (line in Coconut source)
            **{k: func(k, m1[k], v) if k in m1 else v for k, v in m2}}))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithR)  #177 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def difference(m1: OMap[_coconut_typevar_K_7, _coconut_typevar_V_7], m2: OMap[_coconut_typevar_K_7, T.Any]) -> OMap[_coconut_typevar_K_7, _coconut_typevar_V_7]:  #194 (line in Coconut source)
    """
    (\\\\) :: Ord k => OMap k v -> OMap k v' -> OMap k v
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(filter)(lambda k, _: k not in m2, m1)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #194 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def intersectionL(m1: OMap[_coconut_typevar_K_8, _coconut_typevar_V_8], m2: OMap[_coconut_typevar_K_8, T.Any]) -> OMap[_coconut_typevar_K_8, _coconut_typevar_V_8]:  #201 (line in Coconut source)
    """
    (|/\\) :: Ord k => OMap k v -> OMap k v' -> OMap k v
    -- the first map's values, in its order
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(filter)(lambda k, _: k in m2, m1)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionL)  #201 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def intersectionR(m1: OMap[_coconut_typevar_K_9, _coconut_typevar_V_9], m2: OMap[_coconut_typevar_K_9, T.Any]) -> OMap[_coconut_typevar_K_9, _coconut_typevar_V_9]:  #209 (line in Coconut source)
    """
    (/\\|) :: Ord k => OMap k v -> OMap k v' -> OMap k v
    -- the first map's values, in the second's order
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(intersectionWith)(lambda _, _w, v: v, m2, m1)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionR)  #209 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def intersectionWith(  #217 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_K_10, _coconut_typevar_V_10, _coconut_typevar_W_1], _coconut_typevar_X_0],  #218 (line in Coconut source)
    m1: OMap[_coconut_typevar_K_10, _coconut_typevar_V_10],  #219 (line in Coconut source)
    m2: OMap[_coconut_typevar_K_10, _coconut_typevar_W_1]  #220 (line in Coconut source)
    ) -> OMap[_coconut_typevar_K_10, _coconut_typevar_X_0]:  #221 (line in Coconut source)
    """
    intersectionWith :: Ord k => (k -> v -> v' -> v'') -> OMap k v -> OMap k v' -> OMap k v''
    -- in the first map's order
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(_coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1 if k in m2}))  #226 (line in Coconut source)


# Changing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #217 (line in Coconut source)


_coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", infer_variance=True)  #232 (line in Coconut source)
_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def delete(k: T.Any, m: OMap[_coconut_typevar_K_11, _coconut_typevar_V_11]) -> OMap[_coconut_typevar_K_11, _coconut_typevar_V_11]:  #232 (line in Coconut source)
    """
    delete :: Ord k => k -> OMap k v -> OMap k v
    """  #235 (line in Coconut source)
    if k in m:  #236 (line in Coconut source)
        return _coconut_tail_call_of(filter)(lambda k2, _: k2 != k, m)  #236 (line in Coconut source)
    return m  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #232 (line in Coconut source)


_coconut_typevar_K_12 = _coconut.typing.TypeVar("_coconut_typevar_K_12", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_K_12, _coconut_typevar_V_12], bool], m: OMap[_coconut_typevar_K_12, _coconut_typevar_V_12]) -> OMap[_coconut_typevar_K_12, _coconut_typevar_V_12]:  #239 (line in Coconut source)
    """
    filter :: Ord k => (k -> v -> Bool) -> OMap k v -> OMap k v
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(OMap)(_coconut_frozendict({k: v for k, v in m if pred(k, v)}))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #239 (line in Coconut source)


_coconut_typevar_K_13 = _coconut.typing.TypeVar("_coconut_typevar_K_13", infer_variance=True)  #246 (line in Coconut source)
_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[_coconut_typevar_V_13]], Maybe[_coconut_typevar_V_13]], k: _coconut_typevar_K_13, m: OMap[_coconut_typevar_K_13, _coconut_typevar_V_13]) -> OMap[_coconut_typevar_K_13, _coconut_typevar_V_13]:  #246 (line in Coconut source)
    """
    alter :: Ord k => (Maybe v -> Maybe v) -> k -> OMap k v -> OMap k v
    -- changes, inserts, or deletes the value of a key; a new one goes last
    """  #250 (line in Coconut source)
    _coconut_case_match_to_1 = func(lookup(k, m))  #251 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #252 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #252 (line in Coconut source)
        _coconut_match_set_name_v = _coconut.unmatched  #252 (line in Coconut source)
        v = _coconut.unmatched  #252 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #252 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #252 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_3[0]  #252 (line in Coconut source)
            _coconut_case_match_check_1 = True  #252 (line in Coconut source)
    if _coconut_case_match_check_1:  #252 (line in Coconut source)
        v = _coconut_match_set_name_v  #252 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #252 (line in Coconut source)
        return _coconut_tail_call_of(snoc)(m, (k, v))  #252 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #253 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #253 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #253 (line in Coconut source)
                _coconut_case_match_check_1 = True  #253 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #253 (line in Coconut source)
            return _coconut_tail_call_of(delete)(k, m)  #253 (line in Coconut source)


    # Looking into them:


    if _coconut_case_match_check_1 is False:  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #251 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #251 (line in Coconut source)
                _coconut.match_already_handled()  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #251 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #251 (line in Coconut source)

    raise _coconut_MatchError('match func(lookup(k, m)):', _coconut_case_match_to_1)  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #246 (line in Coconut source)


def null(m: OMap[T.Any, T.Any]) -> bool:  #259 (line in Coconut source)
    """
    null :: OMap k v -> Bool
    """  #262 (line in Coconut source)
    return not m  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #259 (line in Coconut source)


def size(m: OMap[T.Any, T.Any]) -> int:  #266 (line in Coconut source)
    """
    size :: OMap k v -> Int
    """  #269 (line in Coconut source)
    return len(m)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #266 (line in Coconut source)


def member(k: T.Any, m: OMap[T.Any, T.Any]) -> bool:  #273 (line in Coconut source)
    """
    member :: Ord k => k -> OMap k v -> Bool
    """  #276 (line in Coconut source)
    return k in m  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #273 (line in Coconut source)


def notMember(k: T.Any, m: OMap[T.Any, T.Any]) -> bool:  #280 (line in Coconut source)
    """
    notMember :: Ord k => k -> OMap k v -> Bool
    """  #283 (line in Coconut source)
    return k not in m  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #280 (line in Coconut source)


_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def lookup(k: T.Any, m: OMap[T.Any, _coconut_typevar_V_14]) -> Maybe[_coconut_typevar_V_14]:  #287 (line in Coconut source)
    """
    lookup :: Ord k => k -> OMap k v -> Maybe v
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(k, m.entries)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def findIndex(k: T.Any, m: OMap[T.Any, T.Any]) -> Maybe[Index]:  #294 (line in Coconut source)
    """
    findIndex :: Ord k => k -> OMap k v -> Maybe Index
    """  #297 (line in Coconut source)
    if k in m:  #298 (line in Coconut source)
        return _coconut_tail_call_of(Just)([*m.entries,].index(k))  #298 (line in Coconut source)
    return nothing  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #294 (line in Coconut source)


_coconut_typevar_K_14 = _coconut.typing.TypeVar("_coconut_typevar_K_14", infer_variance=True)  #301 (line in Coconut source)
_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def elemAt(m: OMap[_coconut_typevar_K_14, _coconut_typevar_V_15], i: Index) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_14, _coconut_typevar_V_15])]:  #301 (line in Coconut source)
    """
    elemAt :: OMap k v -> Index -> Maybe (k, v)
    """  #304 (line in Coconut source)
    if 0 <= i < len(m):  #305 (line in Coconut source)
        return _coconut_tail_call_of(Just)(assocs(m)[i])  #305 (line in Coconut source)
    return nothing  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #301 (line in Coconut source)


_coconut_typevar_K_15 = _coconut.typing.TypeVar("_coconut_typevar_K_15", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_V_16 = _coconut.typing.TypeVar("_coconut_typevar_V_16", infer_variance=True)  #308 (line in Coconut source)

def assocs(m: OMap[_coconut_typevar_K_15, _coconut_typevar_V_16]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_K_15, _coconut_typevar_V_16])]:  #308 (line in Coconut source)
    """
    assocs :: OMap k v -> [(k, v)]
    -- in the order of the map
    """  #312 (line in Coconut source)
    return [*m,]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #308 (line in Coconut source)


_coconut_typevar_K_16 = _coconut.typing.TypeVar("_coconut_typevar_K_16", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_V_17 = _coconut.typing.TypeVar("_coconut_typevar_V_17", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def toAscList(m: OMap[_coconut_typevar_K_16, _coconut_typevar_V_17]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_K_16, _coconut_typevar_V_17])]:  #316 (line in Coconut source)
    """
    toAscList :: OMap k v -> [(k, v)]
    -- in the order of the keys
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toAscList)(m.entries)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscList)  #316 (line in Coconut source)


_coconut_typevar_K_17 = _coconut.typing.TypeVar("_coconut_typevar_K_17", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_V_18 = _coconut.typing.TypeVar("_coconut_typevar_V_18", infer_variance=True)  #324 (line in Coconut source)

def toMap(m: OMap[_coconut_typevar_K_17, _coconut_typevar_V_18]) -> T.Mapping[_coconut_typevar_K_17, _coconut_typevar_V_18]:  #324 (line in Coconut source)
    """
    toMap :: OMap k v -> Map k v
    """  #327 (line in Coconut source)
    return m.entries  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #324 (line in Coconut source)


__all__ = ["_coconut_op_U7c_U3c", "_coconut_op_U3e_U7c", "_coconut_op_U3c_U3e_U7c", "_coconut_op_U7c_U3c_U3e",  #331 (line in Coconut source)
    "BiasL",  #336 (line in Coconut source)
    "BiasR",  #337 (line in Coconut source)
    "Index",  #338 (line in Coconut source)
    "empty", "_coconut_op_U21", "_coconut_op_U21_U3f",  #339 (line in Coconut source)
    "OMap",  #342 (line in Coconut source)
    "singleton",  #343 (line in Coconut source)
    "fromList",  #344 (line in Coconut source)
    "cons",  #345 (line in Coconut source)
    "snoc",  #346 (line in Coconut source)
    "unionWithL",  #347 (line in Coconut source)
    "unionWithR",  #348 (line in Coconut source)
    "difference",  #349 (line in Coconut source)
    "intersectionL",  #350 (line in Coconut source)
    "intersectionR",  #351 (line in Coconut source)
    "intersectionWith",  #352 (line in Coconut source)
    "delete",  #353 (line in Coconut source)
    "filter",  #354 (line in Coconut source)
    "alter",  #355 (line in Coconut source)
    "null",  #356 (line in Coconut source)
    "size",  #357 (line in Coconut source)
    "member",  #358 (line in Coconut source)
    "notMember",  #359 (line in Coconut source)
    "lookup",  #360 (line in Coconut source)
    "findIndex",  #361 (line in Coconut source)
    "elemAt",  #362 (line in Coconut source)
    "assocs",  #363 (line in Coconut source)
    "toAscList",  #364 (line in Coconut source)
    "toMap"]  #365 (line in Coconut source)
