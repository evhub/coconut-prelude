#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x56a6c322

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Data/Semialign.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semialign: zipping that keeps the leftovers (the semialign package).
align pairs up two structures into one of Data.These's Theses, with a This or
a That wherever only one of them has a value:

    align([1, 2, 3], "ab") == [These(1, "a"), These(2, "b"), This(3)]
    align(fd{1: "a", 2: "b"}, fd{2: "c"}) == fd{1: This("a"), 2: These("b", "c")}
    salign([[1], [2]], [[3]]) == [[1, 3], [2]]

Instances: lists, tuples, strs, and other iterables (lazily, by
zip_longest), Maybe, Mappings (Data.Map), NonEmpty, Seq, Tree, Identity,
functions, and any type with an __align__(self, func, other) method (which
does alignWith). unalign works on Maybes, Mappings, and types with an
__unalign__ method; for lists, use Data.These's partitionHereThere.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #18 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #18 (line in Coconut source)

from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import Polymorphic  #21 (line in Coconut source)
from prelude.base.classes import _is_function  #21 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #21 (line in Coconut source)
from prelude.base.classes import _iterable_like  #21 (line in Coconut source)
from prelude.base.classes import rebuild  #21 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.Data.These import These_  #32 (line in Coconut source)
from prelude.Data.These import This  #32 (line in Coconut source)
from prelude.Data.These import That  #32 (line in Coconut source)
from prelude.Data.These import These  #32 (line in Coconut source)
from prelude.Data.These import these  #32 (line in Coconut source)
from prelude.Data.These import mergeThese  #32 (line in Coconut source)
from prelude.Data.These import justHere  #32 (line in Coconut source)
from prelude.Data.These import justThere  #32 (line in Coconut source)
from prelude.Data.These import _from_parts  #32 (line in Coconut source)
from prelude.Data.Map import _sorted_dict  #43 (line in Coconut source)
from prelude.Data.Map import lookup as _lookup  #43 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #44 (line in Coconut source)
from prelude.Data.Sequence import Seq  #45 (line in Coconut source)
from prelude.Data.Tree import Node  #46 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #47 (line in Coconut source)


#: what zip_longest fills a shorter iterable with
_missing = sentinel("_missing")  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _present(x: T.Any) -> Maybe[T.Any]:  #54 (line in Coconut source)
    if x is _missing:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #55 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #54 (line in Coconut source)


def _align_items(  #58 (line in Coconut source)
    func: _coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any],  #59 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #60 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #61 (line in Coconut source)
    """alignWith on iterables, lazily (and iterable again when xs and ys are)."""  #63 (line in Coconut source)
    return (starmap)(  #64 (line in Coconut source)
        lambda x, y: func(_from_parts(_present(x), _present(y))),  #65 (line in Coconut source)
        zip_longest(xs, ys, fillvalue=_missing))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_items)  #58 (line in Coconut source)


def _is_list_like(x: T.Any) -> bool:  #69 (line in Coconut source)
    """Whether x is a Haskell list: an iterable that isn't a data type or a Mapping."""  #70 (line in Coconut source)
    return (  #71 (line in Coconut source)
        (_iterable_like)(x) and  #72 (line in Coconut source)
        not (isinstance)(x, _Mapping)  #73 (line in Coconut source)
        and (_is_plain_tuple(x) or not (_coconut.isinstance)(x, tuple)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list_like)  #69 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def alignWith(func: _coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #78 (line in Coconut source)
        """
    alignWith :: Semialign f => (These a b -> c) -> f a -> f b -> f c
    -- align, then fmap func
    """  #78 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_item_0 = xs  #84 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        _coconut_case_item_1 = ys  #84 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #84 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #84 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_0  #84 (line in Coconut source)
            _coconut_case_ys_0 = _coconut_case_item_1  #84 (line in Coconut source)
            return _coconut_case_xs_0  #84 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #85 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_2):  #85 (line in Coconut source)
            _coconut_case_ys_1 = _coconut_sentinel  #85 (line in Coconut source)
            _coconut_case_xs_1 = xs  #85 (line in Coconut source)
            return alignWith(func, (asTypeOf)(_coconut_case_xs_1, _coconut_case_ys_1), _coconut_case_ys_1)  #85 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(ys, _coconut_case_instance_3):  #86 (line in Coconut source)
            _coconut_case_ys_2 = ys  #86 (line in Coconut source)
            return alignWith(func, xs, (asTypeOf)(_coconut_case_ys_2, xs))  #86 (line in Coconut source)
        _coconut_case_xs_2 = xs  #87 (line in Coconut source)
        _coconut_case_ys_3 = ys  #87 (line in Coconut source)
        if (defines)(_coconut_case_xs_2, "__align__"):  #87 (line in Coconut source)
            return method(_coconut_case_xs_2, "__align__")(func, _coconut_case_ys_3)  #87 (line in Coconut source)
        _coconut_case_item_2 = xs  #88 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #88 (line in Coconut source)
        _coconut_case_item_3 = ys  #88 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #88 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #88 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_5)  #88 (line in Coconut source)
            return Nothing()  #88 (line in Coconut source)
        _coconut_case_item_4 = xs  #89 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        _coconut_case_item_5 = ys  #89 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            m = n = _coconut_sentinel  #89 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_4, Just) or _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_6))  #93 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_5, Just) or _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_7))  #93 (line in Coconut source)
            return Just(func(_from_parts(m, n)))  #93 (line in Coconut source)
        _coconut_case_item_6 = xs  #94 (line in Coconut source)
        _coconut_case_item_7 = ys  #94 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_xs_3 = _coconut_sentinel  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, NonEmpty)  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, NonEmpty)  #94 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(_coconut_case_item_7))[0]  #94 (line in Coconut source)
            _coconut_case_ys_4 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(_coconut_case_item_7))[1]  #94 (line in Coconut source)
            return NonEmpty(  #94 (line in Coconut source)
                func(These(_coconut_case_x_0, _coconut_case_y_0)), list(_align_items(func, _coconut_case_xs_3, _coconut_case_ys_4)))  #95 (line in Coconut source)
        _coconut_case_item_8 = xs  #97 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Seq, _coconut.typing.cast(Seq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        _coconut_case_item_9 = ys  #97 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Seq, _coconut.typing.cast(Seq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_case_ys_5 = _coconut_sentinel  #97 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_8)  #101 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_9)  #101 (line in Coconut source)
            return Seq(*_align_items(func, _coconut_case_xs_4, _coconut_case_ys_5))  #101 (line in Coconut source)
        _coconut_case_item_10 = xs  #102 (line in Coconut source)
        _coconut_case_item_11 = ys  #102 (line in Coconut source)
        if _coconut.bool():  #102 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Identity)  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Identity)  #102 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Identity)(_coconut_case_item_11))[0]  #102 (line in Coconut source)
            return Identity(func(These(_coconut_case_x_1, _coconut_case_y_1)))  #102 (line in Coconut source)
        # the subtrees on only one side are mapped whole
        _coconut_case_item_12 = xs  #104 (line in Coconut source)
        _coconut_case_item_13 = ys  #104 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_xs_5 = _coconut_sentinel  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Node)  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Node)  #104 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_13))[0]  #104 (line in Coconut source)
            _coconut_case_ys_6 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_13))[1]  #104 (line in Coconut source)
            return Node(  #104 (line in Coconut source)
                func(These(_coconut_case_x_2, _coconut_case_y_2)),  #105 (line in Coconut source)
                alignWith(_coconut_partial(  #106 (line in Coconut source)
                    these, _coconut_partial(fmap, _coconut_forward_compose(This, func)), _coconut_partial(fmap, _coconut_forward_compose(That, func)), _coconut_partial(alignWith, func)), _coconut_case_xs_5, _coconut_case_ys_6))  #107 (line in Coconut source)
        _coconut_case_item_14 = xs  #110 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        _coconut_case_item_15 = ys  #110 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_xs_6 = _coconut_case_ys_7 = _coconut_sentinel  #110 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_14, _coconut_case_instance_10)  #110 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_15, _coconut_case_instance_11)  #110 (line in Coconut source)
            return _sorted_dict(  #111 (line in Coconut source)
                ((k, func(_from_parts(_lookup(k, _coconut_case_xs_6), _lookup(k, _coconut_case_ys_7))))  #112 (line in Coconut source)
                for k in set(_coconut_case_xs_6) | set(_coconut_case_ys_7)))  #113 (line in Coconut source)
        _coconut_case_item_16 = xs  #115 (line in Coconut source)
        _coconut_case_item_17 = ys  #115 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_xs_7 = _coconut_case_ys_8 = _coconut_sentinel  #115 (line in Coconut source)
            if (isinstance)(_coconut_case_xs_7, _Sequence):  #119 (line in Coconut source)
                return rebuild(  #120 (line in Coconut source)
                    _coconut_case_xs_7, _align_items(func, _coconut_case_xs_7, _coconut_case_ys_8))  #121 (line in Coconut source)
        _coconut_case_item_18 = xs  #123 (line in Coconut source)
        _coconut_case_item_19 = ys  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            _coconut_case_xs_8 = _coconut_case_ys_9 = _coconut_sentinel  #123 (line in Coconut source)
            return _align_items(func, _coconut_case_xs_8, _coconut_case_ys_9)  #123 (line in Coconut source)
        _coconut_case_item_20 = xs  #124 (line in Coconut source)
        _coconut_case_item_21 = ys  #124 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_xs_9 = _coconut_case_ys_10 = _coconut_sentinel  #124 (line in Coconut source)
            return lambda arg: func(These(_coconut_case_xs_9(arg), _coconut_case_ys_10(arg)))  #128 (line in Coconut source)
        _coconut_case_xs_10 = _coconut_case_ys_11 = _coconut_sentinel  #129 (line in Coconut source)
        raise TypeError(  #130 (line in Coconut source)
            f"can't align a {type(_coconut_case_xs_10).__name__} with a {type(_coconut_case_ys_11).__name__} (no Semialign instance)")  #131 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": '_coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any]', "xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #78 (line in Coconut source)
    def alignWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    alignWith :: Semialign f => (These a b -> c) -> f a -> f b -> f c
    -- align, then fmap func
    """  #78 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #78 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #78 (line in Coconut source)
        while True:  #78 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #84 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Polymorphic):  #84 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_0  #84 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_1, Polymorphic):  #84 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_1  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #84 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #84 (line in Coconut source)

                    return xs  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #85 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #85 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_4  #85 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #85 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    func = _coconut_match_set_name_func  #85 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #85 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #85 (line in Coconut source)

                    try:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = alignWith is _coconut_recursive_func_0  #85 (line in Coconut source)
                    except _coconut.NameError:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = False  #85 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #85 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, (asTypeOf)(xs, ys), ys)  #85 (line in Coconut source)
                        continue  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        return _coconut_tail_call_of(alignWith)(func, (asTypeOf)(xs, ys), ys)  #85 (line in Coconut source)


            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #86 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #86 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #86 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_5  #86 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #86 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Polymorphic):  #86 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_7  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    func = _coconut_match_set_name_func  #86 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #86 (line in Coconut source)

                    try:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = alignWith is _coconut_recursive_func_0  #86 (line in Coconut source)
                    except _coconut.NameError:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = False  #86 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #86 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, xs, (asTypeOf)(ys, xs))  #86 (line in Coconut source)
                        continue  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        return _coconut_tail_call_of(alignWith)(func, xs, (asTypeOf)(ys, xs))  #86 (line in Coconut source)


            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #87 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #87 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #87 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_9  #87 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_10  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    func = _coconut_match_set_name_func  #87 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #87 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #87 (line in Coconut source)
                    if (defines)(xs, "__align__"):  #87 (line in Coconut source)

                        return _coconut_tail_call_of(method(xs, "__align__"))(func, ys)  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 3:  #88 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #88 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #88 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (_coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #88 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #88 (line in Coconut source)
                            _coconut_match_check_0 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Nothing, 'Nothing', 0, ())  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #89 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #89 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_15  #89 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_16  #89 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_17  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)
                    if not _coconut_match_check_0:  #89 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or  #89 (line in Coconut source)
                            _coconut_type(Just) is _coconut_type else  #92 (line in Coconut source)
                            _coconut_checkable(Just)):  #93 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)

                    if not _coconut_match_check_0:  #89 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_16  #89 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #89 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)

                if _coconut_match_check_0:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)
                    if not _coconut_match_check_0:  #89 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or  #89 (line in Coconut source)
                            _coconut_type(Just) is _coconut_type else  #92 (line in Coconut source)
                            _coconut_checkable(Just)):  #93 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)

                    if not _coconut_match_check_0:  #89 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_17  #89 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #89 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)

                if _coconut_match_check_0:  #89 (line in Coconut source)
                    func = _coconut_match_set_name_func  #89 (line in Coconut source)
                    m = _coconut_match_set_name_m  #89 (line in Coconut source)
                    n = _coconut_match_set_name_n  #89 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(func(_from_parts(m, n)))  #93 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #94 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2]  #94 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_24, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))) and (_coconut.isinstance(_coconut_match_temp_25, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))):  #94 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #94 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #94 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_26[1]  #94 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_27[0]  #94 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_27[1]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #94 (line in Coconut source)
                            _coconut_match_check_0 = None  #94 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, NonEmpty, 'NonEmpty', 2, ())  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    func = _coconut_match_set_name_func  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #94 (line in Coconut source)
                    y = _coconut_match_set_name_y  #94 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #94 (line in Coconut source)

                    return _coconut_tail_call_of(NonEmpty)(  #94 (line in Coconut source)
                        func(These(x, y)), list(_align_items(func, xs, ys)))  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #97 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #97 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #97 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_28  #97 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, Seq):  #97 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_29  #97 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_30, Seq):  #97 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_30  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    func = _coconut_match_set_name_func  #97 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #97 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #97 (line in Coconut source)

                    return _coconut_tail_call_of(Seq)(*_align_items(func, xs, ys))  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #102 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #102 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #102 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_31, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity))) and (_coconut.isinstance(_coconut_match_temp_32, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity))):  #102 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #102 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_33[0]  #102 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_34[0]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #102 (line in Coconut source)
                            _coconut_match_check_0 = None  #102 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_31, Identity, 'Identity', 1, ())  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    func = _coconut_match_set_name_func  #102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #102 (line in Coconut source)
                    y = _coconut_match_set_name_y  #102 (line in Coconut source)

                    return _coconut_tail_call_of(Identity)(func(These(x, y)))  #102 (line in Coconut source)


            if not _coconut_match_check_0:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #104 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #104 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_35, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))) and (_coconut.isinstance(_coconut_match_temp_36, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))):  #104 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #104 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #104 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_37[1]  #104 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[0]  #104 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_38[1]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #104 (line in Coconut source)
                            _coconut_match_check_0 = None  #104 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, Node, 'Node', 2, ())  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    func = _coconut_match_set_name_func  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #104 (line in Coconut source)
                    y = _coconut_match_set_name_y  #104 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #104 (line in Coconut source)

                    return _coconut_tail_call_of(Node)(  #104 (line in Coconut source)
                        func(These(x, y)),  #105 (line in Coconut source)
                        alignWith(  #106 (line in Coconut source)
                            _coconut_partial(these, _coconut_partial(fmap, _coconut_forward_compose(This, func)), _coconut_partial(fmap, _coconut_forward_compose(That, func)), _coconut_partial(alignWith, func)), xs, ys))  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #110 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #110 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #110 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39  #110 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_40, _Mapping):  #110 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_40  #110 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_41, _Mapping):  #110 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_41  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    func = _coconut_match_set_name_func  #110 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #110 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_sorted_dict)(  #111 (line in Coconut source)
                        ((k, func(_from_parts(_lookup(k, xs), _lookup(k, ys))))  #112 (line in Coconut source)
                        for k in set(xs) | set(ys)))  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #115 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #115 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #115 (line in Coconut source)
                    if (_is_list_like)(_coconut_match_temp_43):  #115 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_43  #115 (line in Coconut source)
                        if (_is_list_like)(_coconut_match_temp_44):  #115 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_44  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    func = _coconut_match_set_name_func  #115 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #115 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #115 (line in Coconut source)
                    if (isinstance)(xs, _Sequence):  #119 (line in Coconut source)

                        return _coconut_tail_call_of(rebuild)(  #120 (line in Coconut source)
                            xs, _align_items(func, xs, ys))  #121 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #123 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #123 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #123 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_45  #123 (line in Coconut source)
                    if (_is_list_like)(_coconut_match_temp_46):  #123 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_46  #123 (line in Coconut source)
                        if (_is_list_like)(_coconut_match_temp_47):  #123 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_47  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    func = _coconut_match_set_name_func  #123 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #123 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #123 (line in Coconut source)

                    return _coconut_tail_call_of(_align_items)(func, xs, ys)  #123 (line in Coconut source)

            if not _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #124 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #124 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_48  #124 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_49):  #124 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_49  #124 (line in Coconut source)
                        if (_is_function)(_coconut_match_temp_50):  #124 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_50  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    func = _coconut_match_set_name_func  #124 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #124 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #124 (line in Coconut source)

                    return lambda arg: func(These(xs(arg), ys(arg)))  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #129 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #129 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_51  #129 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_52  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #129 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #129 (line in Coconut source)

                    raise TypeError(  #130 (line in Coconut source)
                        f"can't align a {type(xs).__name__} with a {type(ys).__name__} (no Semialign instance)")  #131 (line in Coconut source)



            if not _coconut_match_check_0:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alignWith', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #78 (line in Coconut source)
            return None  #78 (line in Coconut source)

    _coconut_recursive_func_0 = alignWith  #78 (line in Coconut source)



@_coconut_tco  #135 (line in Coconut source)
def align(xs: T.Any, ys: T.Any) -> T.Any:  #135 (line in Coconut source)
    """
    align :: Semialign f => f a -> f b -> f (These a b)
    -- a These for every position in either: These(x, y) where both have a
    --  value, This(x) where only xs does, and That(y) where only ys does
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(ident, xs, ys)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #135 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def salign(xs: T.Any, ys: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    salign :: (Semialign f, Semigroup a) => f a -> f a -> f a
    -- align, mappending the values where both have one
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(_coconut_partial(mergeThese, mappend), xs, ys)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(salign)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def padZipWith(  #152 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any]], T.Any],  #153 (line in Coconut source)
    xs: T.Any,  #154 (line in Coconut source)
    ys: T.Any  #155 (line in Coconut source)
    ) -> T.Any:  #156 (line in Coconut source)
    """
    padZipWith :: Semialign f => (Maybe a -> Maybe b -> c) -> f a -> f b -> f c
    -- zipWith, with Nothing for a missing value (func takes two arguments)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(lambda t: func(justHere(t), justThere(t)), xs, ys)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padZipWith)  #152 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def padZip(xs: T.Any, ys: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    padZip :: Semialign f => f a -> f b -> f (Maybe a, Maybe b)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(padZipWith)(lambda x, y: (x, y), xs, ys)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padZip)  #164 (line in Coconut source)


def lpadZipWith(  #171 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[T.Any], T.Any], T.Any],  #172 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #173 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #174 (line in Coconut source)
    """
    lpadZipWith :: (Maybe a -> b -> c) -> [a] -> [b] -> [c]
    -- one result per element of ys, with Nothing once xs runs out (lazy)
    """  #179 (line in Coconut source)
    return (  #180 (line in Coconut source)
        (map)(lambda t: func(justHere(t), t.y),  #183 (line in Coconut source)
        (filter)(lambda t: not (isinstance)(t, This),  #182 (line in Coconut source)
        _align_items(ident, xs, ys))))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpadZipWith)  #171 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def lpadZip(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[Maybe[T.Any], T.Any])]:  #187 (line in Coconut source)
    """
    lpadZip :: [a] -> [b] -> [(Maybe a, b)]
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(lpadZipWith)(lambda x, y: (x, y), xs, ys)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpadZip)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def rpadZipWith(  #194 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, Maybe[T.Any]], T.Any],  #195 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #196 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #197 (line in Coconut source)
    """
    rpadZipWith :: (a -> Maybe b -> c) -> [a] -> [b] -> [c]
    -- one result per element of xs, with Nothing once ys runs out (lazy)
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(lpadZipWith)(lambda y, x: func(x, y), ys, xs)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpadZipWith)  #194 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def rpadZip(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Maybe[T.Any]])]:  #206 (line in Coconut source)
    """
    rpadZip :: [a] -> [b] -> [(a, Maybe b)]
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(rpadZipWith)(lambda x, y: (x, y), xs, ys)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpadZip)  #206 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def unalign(ts: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #213 (line in Coconut source)
        """
    unalign :: Unalign f => f (These a b) -> (f a, f b)
    -- the here values and the there values, each where it was
    """  #213 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_ts_0 = ts  #219 (line in Coconut source)
        if (defines)(_coconut_case_ts_0, "__unalign__"):  #219 (line in Coconut source)
            return method(_coconut_case_ts_0, "__unalign__")()  #219 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #220 (line in Coconut source)
        if _coconut.is_instance(ts, _coconut_case_instance_12):  #220 (line in Coconut source)
            return (Nothing(), Nothing())  #220 (line in Coconut source)
        if _coconut.isinstance(ts, Just):  #221 (line in Coconut source)
            _coconut_case_t_0 = _coconut_sentinel  #221 (line in Coconut source)
            return (justHere(_coconut_case_t_0), justThere(_coconut_case_t_0))  #221 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #222 (line in Coconut source)
        if _coconut.is_instance(ts, _coconut_case_instance_13):  #223 (line in Coconut source)
            _coconut_case_ts_1 = _coconut_sentinel  #222 (line in Coconut source)
            return (_coconut_frozendict({k: t.x for k, t in _coconut_case_ts_1.items() if not (isinstance)(t, That)}),  #223 (line in Coconut source)
                _coconut_frozendict({k: t.y for k, t in _coconut_case_ts_1.items() if not (isinstance)(t, This)}))  #224 (line in Coconut source)
        _coconut_case_ts_2 = _coconut_sentinel  #226 (line in Coconut source)
        raise TypeError(f"can't unalign a {type(_coconut_case_ts_2).__name__} (no Unalign instance)")  #227 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 ts', {"ts": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #213 (line in Coconut source)
    def unalign(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """
    unalign :: Unalign f => f (These a b) -> (f a, f b)
    -- the here values and the there values, each where it was
    """  #213 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #219 (line in Coconut source)
                _coconut_match_set_name_ts = _coconut_match_temp_53  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #219 (line in Coconut source)
                if (defines)(ts, "__unalign__"):  #219 (line in Coconut source)

                    return _coconut_tail_call_of(method(ts, "__unalign__"))()  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #220 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_1 = True  #220 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #220 (line in Coconut source)
                        _coconut_match_check_1 = None  #220 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_54, Nothing, 'Nothing', 0, ())  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)

                return (Nothing(), Nothing())  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #221 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_57[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #221 (line in Coconut source)
                        _coconut_match_check_1 = None  #221 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_56, Just, 'Just', 1, ())  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                t = _coconut_match_set_name_t  #221 (line in Coconut source)

                return (justHere(t), justThere(t))  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #222 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, _Mapping):  #222 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_match_temp_58  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #222 (line in Coconut source)

                return (_coconut_frozendict({k: t.x for k, t in ts.items() if not (isinstance)(t, That)}),  #223 (line in Coconut source)
                    _coconut_frozendict({k: t.y for k, t in ts.items() if not (isinstance)(t, This)}))  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #226 (line in Coconut source)
                _coconut_match_set_name_ts = _coconut_match_temp_59  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #226 (line in Coconut source)

                raise TypeError(f"can't unalign a {type(ts).__name__} (no Unalign instance)")  #227 (line in Coconut source)



        if not _coconut_match_check_1:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unalign', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #213 (line in Coconut source)




@_coconut_tco  #230 (line in Coconut source)
def unalignWith(func: _coconut.typing.Callable[[T.Any], These_[T.Any, T.Any]], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #230 (line in Coconut source)
    """
    unalignWith :: Unalign f => (c -> These a b) -> f c -> (f a, f b)
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(unalign)(fmap(func, xs))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unalignWith)  #230 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "align",  #238 (line in Coconut source)
    "alignWith",  #239 (line in Coconut source)
    "salign",  #240 (line in Coconut source)
    "padZip",  #241 (line in Coconut source)
    "padZipWith",  #242 (line in Coconut source)
    "lpadZip",  #243 (line in Coconut source)
    "lpadZipWith",  #244 (line in Coconut source)
    "rpadZip",  #245 (line in Coconut source)
    "rpadZipWith",  #246 (line in Coconut source)
    "unalign",  #247 (line in Coconut source)
    "unalignWith"]  #248 (line in Coconut source)
