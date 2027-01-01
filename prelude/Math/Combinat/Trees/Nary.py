#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89b1044b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/Combinat/Trees/Nary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Trees.Nary: trees whose nodes can have any number of children,
those of Data.Tree.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.instances import instance  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #11 (line in Coconut source)
from prelude.Data.Tree import foldTree  #12 (line in Coconut source)
from prelude.Data.Tree import Forest  #12 (line in Coconut source)
from prelude.Data.Tree import Node  #12 (line in Coconut source)
from prelude.Data.Tree import preorder  #12 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromLines  #13 (line in Coconut source)
from prelude.Math.Combinat.Compositions import compositions  #14 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import binomial  #15 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Multiset import partitionMultiset  #16 (line in Coconut source)
from prelude.Math.Combinat.Sets import listTensor  #17 (line in Coconut source)


@instance(Node)  #20 (line in Coconut source)
class CombinatorialTree():  #21 (line in Coconut source)
    """
    instance HasNumberOfNodes (Tree a)
    instance HasNumberOfLeaves (Tree a)
    instance DrawASCII (Tree ())
    """  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __numberOfNodes__(self: T.Any) -> int:  #27 (line in Coconut source)
        return _coconut_tail_call_of(countTreeNodes)(self)  #27 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def __numberOfLeaves__(self: T.Any) -> int:  #28 (line in Coconut source)
        return _coconut_tail_call_of(countTreeLeaves)(self)  #28 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __ascii__(self: T.Any) -> ASCII:  #29 (line in Coconut source)
        return _coconut_tail_call_of(asciiTreeVertical_)(self)  #29 (line in Coconut source)


    # Enumerating them:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def regularNaryTrees(degree: int, n: int) -> T.List[Node[Unit]]:  #35 (line in Coconut source)
    """
    regularNaryTrees :: Int -> Int -> [Tree ()]
    -- all of those with n nodes that aren't leaves, each of which has as many children
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(semiRegularTrees)([degree,], n)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regularNaryTrees)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def ternaryTrees(n: int) -> T.List[Node[Unit]]:  #43 (line in Coconut source)
    """
    ternaryTrees :: Int -> [Tree ()]
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(regularNaryTrees)(3, n)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ternaryTrees)  #43 (line in Coconut source)


def countRegularNaryTrees(degree: int, n: int) -> int:  #50 (line in Coconut source)
    """
    countRegularNaryTrees :: (Integral a, Integral b) => a -> b -> Integer
    """  #53 (line in Coconut source)
    return binomial(degree * n, n) // ((degree - 1) * n + 1)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countRegularNaryTrees)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def countTernaryTrees(n: int) -> int:  #57 (line in Coconut source)
    """
    countTernaryTrees :: Integral a => a -> Integer
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(countRegularNaryTrees)(3, n)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTernaryTrees)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def semiRegularTrees(degrees: _coconut.typing.Iterable[int], n: int) -> T.List[Node[Unit]]:  #64 (line in Coconut source)
    """
    semiRegularTrees :: [Int] -> Int -> [Tree ()]
    -- all of those with n nodes that aren't leaves, whose numbers of children are among these
    """  #68 (line in Coconut source)
    _coconut_where_found_0 = sorted(frozenset(degrees))  #72 (line in Coconut source)


    if all((degree >= 1 for degree in _coconut_where_found_0)):  #69 (line in Coconut source)
        return _coconut_tail_call_of(_with_degrees)(_coconut_where_found_0, n)  #69 (line in Coconut source)
    return _coconut_tail_call_of(error)("semiRegularTrees: expecting a list of positive integers")  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiRegularTrees)  #64 (line in Coconut source)


def _with_degrees(degrees: T.List[int], n: int) -> T.List[Node[Unit]]:  #75 (line in Coconut source)
    return [  #76 (line in Coconut source)
        Node((), list(children))  #77 (line in Coconut source)
        for degree in degrees  #78 (line in Coconut source)
        for sizes in compositions(degree, n - 1)  #79 (line in Coconut source)
        for children in listTensor([_with_degrees(degrees, size) for size in sizes])  #80 (line in Coconut source)
        ] if n else [Node((), []),]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_degrees)  #75 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def derivTrees(xs: _coconut.typing.Iterable[int]) -> T.List[Node[Unit]]:  #84 (line in Coconut source)
    """
    derivTrees :: [Int] -> [Tree ()]
    -- the trees whose leaves have these heights, if the order of a node's children doesn't matter
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_derived)([x + 1 for x in xs])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivTrees)  #84 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    def _derived(ks: T.List[int]) -> T.List[Node[Unit]]:  #92 (line in Coconut source)

        if any((k <= 0 for k in ks)):  #94 (line in Coconut source)
            return []  #94 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ks,)))  #95 (line in Coconut source)
        if _coconut.isinstance(ks, _coconut.abc.Sequence) and _coconut.len(ks) == 0:  #95 (line in Coconut source)
            return []  #95 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ks,)))  #96 (line in Coconut source)
        if _coconut.isinstance(ks, _coconut.abc.Sequence) and _coconut.len(ks) == 1:  #96 (line in Coconut source)
            n = _coconut_sentinel  #96 (line in Coconut source)
            return [reduce(lambda tree, _: Node((), [tree,]), range(n - 1), Node((), [])),]  #96 (line in Coconut source)
        return [  #97 (line in Coconut source)
            Node((), list(children))  #98 (line in Coconut source)
            for groups in partitionMultiset(ks)  #99 (line in Coconut source)
            for children in listTensor([_derived([k - 1 for k in part]) for part in groups])]  #100 (line in Coconut source)


# Pictures:


else:  #92 (line in Coconut source)
    @_coconut_match_params('0 ks', {"ks": 'T.List[int]', "return": 'T.List[Node[Unit]]'})  #92 (line in Coconut source)
    def _derived(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ks" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ks")  #94 (line in Coconut source)
                _coconut_match_set_name_ks = _coconut_match_temp_0  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                ks = _coconut_match_set_name_ks  #94 (line in Coconut source)
                if any((k <= 0 for k in ks)):  #94 (line in Coconut source)

                    return []  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_0 = False  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if not TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #95 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                    return []  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1):  #96 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_2[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    n = _coconut_match_set_name_n  #96 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #96 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([n])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                    return [reduce(lambda tree, _: Node((), [tree,]), range(n - 1), Node((), [])),]  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ks" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ks")  #97 (line in Coconut source)
                _coconut_match_set_name_ks = _coconut_match_temp_3  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                ks = _coconut_match_set_name_ks  #97 (line in Coconut source)

                return [Node((), list(children))  #98 (line in Coconut source)
                    for groups in partitionMultiset(ks)  #99 (line in Coconut source)
                    for children in listTensor([_derived([k - 1 for k in part]) for part in groups])]  #100 (line in Coconut source)






        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _derived', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




def _drawn(  #107 (line in Coconut source)
    leaf: _coconut.typing.Callable[[T.Any], str],  #108 (line in Coconut source)
    parts: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, str, str, str, str])],  #109 (line in Coconut source)
    tree: Node[T.Any]  #110 (line in Coconut source)
    ) -> T.List[str]:  #111 (line in Coconut source)
    """
    A tree's lines, from what a leaf looks like, and what comes before the first, a middle, and the
    last child's first line and the other lines of a child that isn't the last and that is.
    """  #115 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_middle_0, _coconut_where_end_0, _coconut_where_bar_0, _coconut_where_blank_0 = parts(tree.rootLabel)  #130 (line in Coconut source)


    return [leaf(tree.rootLabel),] if not tree.subForest else [  #116 (line in Coconut source)
        line  #117 (line in Coconut source)
        for i, child in enumerate(tree.subForest)  #118 (line in Coconut source)
        for is_last in (i == len(tree.subForest) - 1,)  #119 (line in Coconut source)
        for before, after in ((  #120 (line in Coconut source)
            _coconut_where_first_0 if i == 0 else _coconut_where_end_0 if is_last else _coconut_where_middle_0, _coconut_where_blank_0 if is_last else _coconut_where_bar_0),)  #121 (line in Coconut source)
        for line in ([  #123 (line in Coconut source)
                (after if j else before) + below  #125 (line in Coconut source)
                for j, below in enumerate(_drawn(leaf, parts, child))  #126 (line in Coconut source)
            ] + ([] if is_last else [_coconut_where_bar_0,]))]  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #107 (line in Coconut source)


def _short(_label: T.Any) -> (_coconut.typing.Tuple[str, str, str, str, str]):  #133 (line in Coconut source)
    return ("@-", "+-", "\\-", "| ", "  ")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_short)  #133 (line in Coconut source)


def _with_label(label: T.Any) -> (_coconut.typing.Tuple[str, str, str, str, str]):  #136 (line in Coconut source)
    _coconut_where_text_0 = show(label)  #143 (line in Coconut source)
    _coconut_where_dashes_0, _coconut_where_spaces_0 = "-" * len(_coconut_where_text_0), " " * len(_coconut_where_text_0)  #144 (line in Coconut source)


    return (f"-({_coconut_where_text_0})-",  #137 (line in Coconut source)
        f" +{_coconut_where_dashes_0}--",  #138 (line in Coconut source)
        f" \\{_coconut_where_dashes_0}--",  #139 (line in Coconut source)
        f" |{_coconut_where_spaces_0}  ",  #140 (line in Coconut source)
        f"  {_coconut_where_spaces_0}  ")  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_label)  #136 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def asciiTreeVertical_(tree: Node[T.Any]) -> ASCII:  #147 (line in Coconut source)
    """
    asciiTreeVertical_ :: Tree a -> ASCII
    -- without the labels
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)(_drawn(lambda _: "-*", _short, tree))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiTreeVertical_)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def asciiTreeVertical(tree: Node[T.Any]) -> ASCII:  #155 (line in Coconut source)
    """
    asciiTreeVertical :: Show a => Tree a -> ASCII
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)(_drawn(lambda x: "-- " + show(x), _with_label, tree))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiTreeVertical)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def asciiTreeVerticalLeavesOnly(tree: Node[T.Any]) -> ASCII:  #162 (line in Coconut source)
    """
    asciiTreeVerticalLeavesOnly :: Show a => Tree a -> ASCII
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)(_drawn(lambda x: "- " + show(x), _short, tree))  #166 (line in Coconut source)


# Parts of a tree:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiTreeVerticalLeavesOnly)  #162 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def classifyTreeNode(tree: Node[_coconut_typevar_A_0]) -> Either[_coconut_typevar_A_0, _coconut_typevar_A_0]:  #172 (line in Coconut source)
        """
    classifyTreeNode :: Tree a -> Either a a
    -- Left for a leaf, and Right for a node with children
    """  #172 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #172 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Node, 2)[0] or Node):  #172 (line in Coconut source)
                pass  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #172 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut.isinstance(tree, Node) and _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[1]  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #178 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #178 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #178 (line in Coconut source)
            return Left(_coconut_case_x_0)  #178 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #179 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(tree))[0]  #179 (line in Coconut source)
            return Right(_coconut_case_x_1)  #179 (line in Coconut source)


        raise _coconut.NotImplementedError  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('1 tree')  #172 (line in Coconut source)
    def classifyTreeNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """
    classifyTreeNode :: Tree a -> Either a a
    -- Left for a leaf, and Right for a node with children
    """  #172 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if not TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #172 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            if not TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))) if _coconut_match_args_len == 1 else False  #178 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #178 (line in Coconut source)
                if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))):  #178 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_5, Node, 'Node', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #178 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #178 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_4[1]  #178 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #178 (line in Coconut source)
                                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                    _coconut_match_check_1 = True  #178 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #178 (line in Coconut source)
                            _coconut_match_check_1 = None  #178 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Node, 'Node', 2, ())  #178 (line in Coconut source)
                if _coconut_match_check_1:  #178 (line in Coconut source)
                    x = _coconut_match_set_name_x  #178 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #178 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Node(x, []))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(x)  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))):  #179 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Node, 'Node', 2) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_1 = True  #179 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #179 (line in Coconut source)
                            _coconut_match_check_1 = None  #179 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Node, 'Node', 2, ())  #179 (line in Coconut source)
                if _coconut_match_check_1:  #179 (line in Coconut source)
                    x = _coconut_match_set_name_x  #179 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(x)  #179 (line in Coconut source)



        if not _coconut_match_check_1:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def classifyTreeNode[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #172 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def isTreeLeaf(tree: Node[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #182 (line in Coconut source)
    """
    isTreeLeaf :: Tree a -> Maybe a
    """  #185 (line in Coconut source)
    if tree.subForest:  #186 (line in Coconut source)
        return nothing  #186 (line in Coconut source)
    return _coconut_tail_call_of(Just)(tree.rootLabel)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTreeLeaf)  #182 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def isTreeNode(tree: Node[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #189 (line in Coconut source)
    """
    isTreeNode :: Tree a -> Maybe a
    """  #192 (line in Coconut source)
    if tree.subForest:  #193 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tree.rootLabel)  #193 (line in Coconut source)
    return nothing  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTreeNode)  #189 (line in Coconut source)


def isTreeLeaf_(tree: Node[T.Any]) -> bool:  #196 (line in Coconut source)
    """
    isTreeLeaf_ :: Tree a -> Bool
    """  #199 (line in Coconut source)
    return not tree.subForest  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTreeLeaf_)  #196 (line in Coconut source)


def isTreeNode_(tree: Node[T.Any]) -> bool:  #203 (line in Coconut source)
    """
    isTreeNode_ :: Tree a -> Bool
    """  #206 (line in Coconut source)
    return not isTreeLeaf_(tree)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTreeNode_)  #203 (line in Coconut source)


def treeNodeNumberOfChildren(tree: Node[T.Any]) -> int:  #210 (line in Coconut source)
    """
    treeNodeNumberOfChildren :: Tree a -> Int
    """  #213 (line in Coconut source)
    return len(tree.subForest)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeNodeNumberOfChildren)  #210 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #217 (line in Coconut source)

def countTreeNodesWith(test: _coconut.typing.Callable[[Node[_coconut_typevar_A_3]], bool], tree: Node[_coconut_typevar_A_3]) -> int:  #217 (line in Coconut source)
    """
    countTreeNodesWith :: (Tree a -> Bool) -> Tree a -> Int
    -- of leaves too
    """  #221 (line in Coconut source)
    return (  #222 (line in Coconut source)
        (sum)(  #226 (line in Coconut source)
        (map)(test,  #225 (line in Coconut source)
        (preorder)(tree))))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTreeNodesWith)  #217 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def countTreeNodes(tree: Node[T.Any]) -> int:  #230 (line in Coconut source)
    """
    countTreeNodes :: Tree a -> Int
    -- without the leaves
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(countTreeNodesWith)(isTreeNode_, tree)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTreeNodes)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def countTreeLeaves(tree: Node[T.Any]) -> int:  #238 (line in Coconut source)
    """
    countTreeLeaves :: Tree a -> Int
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(countTreeNodesWith)(isTreeLeaf_, tree)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTreeLeaves)  #238 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def countTreeLabelsWith(test: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], tree: Node[_coconut_typevar_A_4]) -> int:  #245 (line in Coconut source)
    """
    countTreeLabelsWith :: (a -> Bool) -> Tree a -> Int
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(countTreeNodesWith)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.rootLabel) if TYPE_CHECKING else _coconut.operator.attrgetter("rootLabel")), (test, 0, False)), tree)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countTreeLabelsWith)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _spine(at: int, tree: Node[T.Any], labels: T.List[T.Any]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #252 (line in Coconut source)
    """The labels on the way to a leaf, always by the first (0) or the last child (-1)."""  #253 (line in Coconut source)
    while True:  #252 (line in Coconut source)
        if tree.subForest:  #254 (line in Coconut source)
            try:  #254 (line in Coconut source)
                _coconut_tre_check_0 = _spine is _coconut_recursive_func_0  #254 (line in Coconut source)
            except _coconut.NameError:  #254 (line in Coconut source)
                _coconut_tre_check_0 = False  #254 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #254 (line in Coconut source)
                (at, tree, labels,) = (at, tree.subForest[at], labels + [tree.rootLabel,],)  #254 (line in Coconut source)
                continue  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                return _coconut_tail_call_of(_spine)(at, tree.subForest[at], labels + [tree.rootLabel,])  #254 (line in Coconut source)
        return (labels, tree.rootLabel)  #255 (line in Coconut source)
        return None  #252 (line in Coconut source)


_coconut_recursive_func_0 = _spine  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spine)  #252 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def leftSpine(tree: Node[_coconut_typevar_A_5]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_5], _coconut_typevar_A_5]):  #259 (line in Coconut source)
    """
    leftSpine :: Tree a -> ([a], a)
    -- the labels on the way to the leftmost leaf, and that one's
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_spine)(0, tree, [])  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftSpine)  #259 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def rightSpine(tree: Node[_coconut_typevar_A_6]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], _coconut_typevar_A_6]):  #267 (line in Coconut source)
    """
    rightSpine :: Tree a -> ([a], a)
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_spine)(-1, tree, [])  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightSpine)  #267 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #274 (line in Coconut source)

def leftSpine_(tree: Node[_coconut_typevar_A_7]) -> T.List[_coconut_typevar_A_7]:  #274 (line in Coconut source)
    """
    leftSpine_ :: Tree a -> [a]
    """  #277 (line in Coconut source)
    return leftSpine(tree)[0]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftSpine_)  #274 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #281 (line in Coconut source)

def rightSpine_(tree: Node[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #281 (line in Coconut source)
    """
    rightSpine_ :: Tree a -> [a]
    """  #284 (line in Coconut source)
    return rightSpine(tree)[0]  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightSpine_)  #281 (line in Coconut source)


def leftSpineLength(tree: Node[T.Any]) -> int:  #288 (line in Coconut source)
    """
    leftSpineLength :: Tree a -> Int
    """  #291 (line in Coconut source)
    return (  #292 (line in Coconut source)
        (len)(  #295 (line in Coconut source)
        (leftSpine_)(tree)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftSpineLength)  #288 (line in Coconut source)


def rightSpineLength(tree: Node[T.Any]) -> int:  #299 (line in Coconut source)
    """
    rightSpineLength :: Tree a -> Int
    """  #302 (line in Coconut source)
    return (  #303 (line in Coconut source)
        (len)(  #306 (line in Coconut source)
        (rightSpine_)(tree)))  #305 (line in Coconut source)


# Labelling them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightSpineLength)  #299 (line in Coconut source)


def _numbers(forest: Forest) -> T.List[Node[int]]:  #313 (line in Coconut source)
    return [tree.__fmap__(_coconut.operator.itemgetter((1))) for tree in forest]  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #313 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #318 (line in Coconut source)

def addUniqueLabelsForest(forest: _coconut.typing.Sequence[Node[_coconut_typevar_A_9]]) -> T.List[Node[(_coconut.typing.Tuple[_coconut_typevar_A_9, int])]]:  #318 (line in Coconut source)
    """
    addUniqueLabelsForest :: Forest a -> Forest (a, Int)
    -- with a number for each node, from 1 at the first root
    """  #322 (line in Coconut source)
    return T.cast(T.Any, mapAccumL(  #323 (line in Coconut source)
        lambda n, tree: mapAccumL(lambda n, x: (n + 1, (x, n)), n, tree), 1, forest  #324 (line in Coconut source)
        ))[1]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUniqueLabelsForest)  #318 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #328 (line in Coconut source)

def addUniqueLabelsTree(tree: Node[_coconut_typevar_A_10]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_10, int])]:  #328 (line in Coconut source)
    """
    addUniqueLabelsTree :: Tree a -> Tree (a, Int)
    """  #331 (line in Coconut source)
    return addUniqueLabelsForest([tree,])[0]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUniqueLabelsTree)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def addUniqueLabelsTree_(tree: Node[T.Any]) -> Node[int]:  #335 (line in Coconut source)
    """
    addUniqueLabelsTree_ :: Tree a -> Tree Int
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(addUniqueLabelsTree(tree).__fmap__)(_coconut.operator.itemgetter((1)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUniqueLabelsTree_)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def addUniqueLabelsForest_(forest: Forest) -> T.List[Node[int]]:  #342 (line in Coconut source)
    """
    addUniqueLabelsForest_ :: Forest a -> Forest Int
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of((_numbers))(  #346 (line in Coconut source)
        (addUniqueLabelsForest)(forest))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUniqueLabelsForest_)  #342 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _with_depth(depth: int, tree: Node[T.Any]) -> Node[T.Any]:  #353 (line in Coconut source)
    return _coconut_tail_call_of(Node)(  #354 (line in Coconut source)
        (tree.rootLabel, depth),  #355 (line in Coconut source)
        [_with_depth(depth + 1, child) for child in tree.subForest])  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_depth)  #353 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def labelDepthTree(tree: Node[_coconut_typevar_A_11]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_11, int])]:  #360 (line in Coconut source)
    """
    labelDepthTree :: Tree a -> Tree (a, Int)
    -- with how far each node is from the root
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(_with_depth)(0, tree)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelDepthTree)  #360 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #368 (line in Coconut source)

def labelDepthForest(forest: _coconut.typing.Sequence[Node[_coconut_typevar_A_12]]) -> T.List[Node[(_coconut.typing.Tuple[_coconut_typevar_A_12, int])]]:  #368 (line in Coconut source)
    """
    labelDepthForest :: Forest a -> Forest (a, Int)
    """  #371 (line in Coconut source)
    return list(map(labelDepthTree, forest))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelDepthForest)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def labelDepthTree_(tree: Node[T.Any]) -> Node[int]:  #375 (line in Coconut source)
    """
    labelDepthTree_ :: Tree a -> Tree Int
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(labelDepthTree(tree).__fmap__)(_coconut.operator.itemgetter((1)))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelDepthTree_)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def labelDepthForest_(forest: Forest) -> T.List[Node[int]]:  #382 (line in Coconut source)
    """
    labelDepthForest_ :: Forest a -> Forest Int
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of((_numbers))(  #386 (line in Coconut source)
        (labelDepthForest)(forest))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelDepthForest_)  #382 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def labelNChildrenTree(tree: Node[_coconut_typevar_A_13]) -> Node[(_coconut.typing.Tuple[_coconut_typevar_A_13, int])]:  #393 (line in Coconut source)
    """
    labelNChildrenTree :: Tree a -> Tree (a, Int)
    -- with how many children each node has
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(foldTree)(lambda x, children: Node((x, len(children)), children), tree)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelNChildrenTree)  #393 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #401 (line in Coconut source)

def labelNChildrenForest(forest: _coconut.typing.Sequence[Node[_coconut_typevar_A_14]]) -> T.List[Node[(_coconut.typing.Tuple[_coconut_typevar_A_14, int])]]:  #401 (line in Coconut source)
    """
    labelNChildrenForest :: Forest a -> Forest (a, Int)
    """  #404 (line in Coconut source)
    return list(map(labelNChildrenTree, forest))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelNChildrenForest)  #401 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def labelNChildrenTree_(tree: Node[T.Any]) -> Node[int]:  #408 (line in Coconut source)
    """
    labelNChildrenTree_ :: Tree a -> Tree Int
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(labelNChildrenTree(tree).__fmap__)(_coconut.operator.itemgetter((1)))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelNChildrenTree_)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def labelNChildrenForest_(forest: Forest) -> T.List[Node[int]]:  #415 (line in Coconut source)
    """
    labelNChildrenForest_ :: Forest a -> Forest Int
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of((_numbers))(  #419 (line in Coconut source)
        (labelNChildrenForest)(forest))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelNChildrenForest_)  #415 (line in Coconut source)


__all__ = [  #426 (line in Coconut source)
    "regularNaryTrees",  #427 (line in Coconut source)
    "ternaryTrees",  #428 (line in Coconut source)
    "semiRegularTrees",  #429 (line in Coconut source)
    "countRegularNaryTrees",  #430 (line in Coconut source)
    "countTernaryTrees",  #431 (line in Coconut source)
    "derivTrees",  #432 (line in Coconut source)
    "asciiTreeVertical_",  #433 (line in Coconut source)
    "asciiTreeVertical",  #434 (line in Coconut source)
    "asciiTreeVerticalLeavesOnly",  #435 (line in Coconut source)
    "classifyTreeNode",  #436 (line in Coconut source)
    "isTreeLeaf",  #437 (line in Coconut source)
    "isTreeNode",  #438 (line in Coconut source)
    "isTreeLeaf_",  #439 (line in Coconut source)
    "isTreeNode_",  #440 (line in Coconut source)
    "treeNodeNumberOfChildren",  #441 (line in Coconut source)
    "countTreeNodes",  #442 (line in Coconut source)
    "countTreeLeaves",  #443 (line in Coconut source)
    "countTreeLabelsWith",  #444 (line in Coconut source)
    "countTreeNodesWith",  #445 (line in Coconut source)
    "leftSpine",  #446 (line in Coconut source)
    "rightSpine",  #447 (line in Coconut source)
    "leftSpine_",  #448 (line in Coconut source)
    "rightSpine_",  #449 (line in Coconut source)
    "leftSpineLength",  #450 (line in Coconut source)
    "rightSpineLength",  #451 (line in Coconut source)
    "addUniqueLabelsTree",  #452 (line in Coconut source)
    "addUniqueLabelsForest",  #453 (line in Coconut source)
    "addUniqueLabelsTree_",  #454 (line in Coconut source)
    "addUniqueLabelsForest_",  #455 (line in Coconut source)
    "labelDepthTree",  #456 (line in Coconut source)
    "labelDepthForest",  #457 (line in Coconut source)
    "labelDepthTree_",  #458 (line in Coconut source)
    "labelDepthForest_",  #459 (line in Coconut source)
    "labelNChildrenTree",  #460 (line in Coconut source)
    "labelNChildrenForest",  #461 (line in Coconut source)
    "labelNChildrenTree_",  #462 (line in Coconut source)
    "labelNChildrenForest_"]  #463 (line in Coconut source)
