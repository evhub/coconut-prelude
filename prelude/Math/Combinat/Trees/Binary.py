#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x30784939

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/Combinat/Trees/Binary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Trees.Binary: binary trees, and sequences of nested
parentheses, of which there are as many.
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

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Foldable  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import Traversable  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #11 (line in Coconut source)
from prelude.Data.Tree import Forest  #12 (line in Coconut source)
from prelude.Data.Tree import Node  #12 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromLines  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import hCatTop  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HLeft  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import vCatWith  #13 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VSepEmpty  #13 (line in Coconut source)
from prelude.Math.Combinat.Classes import numberOfLeaves  #21 (line in Coconut source)
from prelude.Math.Combinat.Classes import numberOfNodes  #21 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import catalan  #22 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import catalanTriangle  #22 (line in Coconut source)
from prelude.System.Random import randomR  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_type_first_BinTree(_coconut.type_first['BinTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #27 (line in Coconut source)
@deriving(Ord, Read, Foldable, Traversable)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BinTree'))  #27 (line in Coconut source)
class _coconut_union_BinTree(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    data BinTree a = Branch (BinTree a) (BinTree a) | Leaf a
    -- a binary tree with values in its leaves, whose bind puts trees in their places
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_BinTree[_coconut.typing.Any]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BinTree[_coconut.typing.Any]]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Branch', 'Leaf')  #27 (line in Coconut source)

    if TYPE_CHECKING:  #36 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> BinTree[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
                if _coconut.isinstance(self, Branch) or _coconut.isinstance(self, Leaf):  #36 (line in Coconut source)
                    pass  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #36 (line in Coconut source)
            if _coconut.isinstance(self, Branch):  #38 (line in Coconut source)
                l = self.left  #38 (line in Coconut source)
                r = self.right  #38 (line in Coconut source)
                return Branch(l.__fmap__(func), r.__fmap__(func))  #38 (line in Coconut source)
            if _coconut.isinstance(self, Leaf):  #39 (line in Coconut source)
                x = self.decoration  #39 (line in Coconut source)
                return Leaf(func(x))  #39 (line in Coconut source)

            raise _coconut.NotImplementedError  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #36 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Branch):  #38 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Branch, 'Branch', 2)  #38 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #38 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_2[1]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    l = _coconut_match_set_name_l  #38 (line in Coconut source)
                    r = _coconut_match_set_name_r  #38 (line in Coconut source)
                    func = _coconut_match_set_name_func  #38 (line in Coconut source)

                    return Branch(l.__fmap__(func), r.__fmap__(func))  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Leaf):  #39 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Leaf, 'Leaf', 1)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #39 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return Leaf(func(x))  #39 (line in Coconut source)


            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




    if TYPE_CHECKING:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], BinTree[_coconut_typevar_B_1]]) -> BinTree[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #41 (line in Coconut source)
                if _coconut.isinstance(self, Branch) or _coconut.isinstance(self, Leaf):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #41 (line in Coconut source)
            if _coconut.isinstance(self, Branch):  #43 (line in Coconut source)
                l = self.left  #43 (line in Coconut source)
                r = self.right  #43 (line in Coconut source)
                return Branch(l.__bind__(func), r.__bind__(func))  #43 (line in Coconut source)
            if _coconut.isinstance(self, Leaf):  #44 (line in Coconut source)
                x = self.decoration  #44 (line in Coconut source)
                return func(x)  #44 (line in Coconut source)

            raise _coconut.NotImplementedError  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #41 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not _coconut_match_check_1:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Branch):  #43 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Branch, 'Branch', 2)  #43 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #43 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_8[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_8[1]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    l = _coconut_match_set_name_l  #43 (line in Coconut source)
                    r = _coconut_match_set_name_r  #43 (line in Coconut source)
                    func = _coconut_match_set_name_func  #43 (line in Coconut source)

                    return Branch(l.__bind__(func), r.__bind__(func))  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Leaf):  #44 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, Leaf, 'Leaf', 1)  #44 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10  #44 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #44 (line in Coconut source)


            if _coconut_match_check_1 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    @staticmethod  #46 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> BinTree[_coconut_typevar_B_2]:  #47 (line in Coconut source)
        return Leaf(x)  #47 (line in Coconut source)


    def __numberOfNodes__(self: _coconut.typing.Union[Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)
        _coconut_case_match_to_0 = self  #49 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #50 (line in Coconut source)
            _coconut_match_set_name_l = _coconut.unmatched  #50 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #50 (line in Coconut source)
            l = _coconut.unmatched  #50 (line in Coconut source)
            r = _coconut.unmatched  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Branch):  #50 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_0, Branch, 'Branch', 2)  #50 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #50 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_12[0]  #50 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_12[1]  #50 (line in Coconut source)
                _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0:  #50 (line in Coconut source)
            l = _coconut_match_set_name_l  #50 (line in Coconut source)
            r = _coconut_match_set_name_r  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return numberOfNodes(l) + numberOfNodes(r) + 1  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Leaf):  #51 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_0, Leaf, 'Leaf', 1)  #51 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #51 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
                return 0  #51 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Branch) or _coconut.isinstance(_coconut_case_match_to_0, Leaf):  #49 (line in Coconut source)
                    _coconut.match_already_handled()  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #49 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #49 (line in Coconut source)

        raise _coconut_MatchError('def __numberOfNodes__(self) -> int = match self:', _coconut_case_match_to_0)  #49 (line in Coconut source)


    def __numberOfLeaves__(self: _coconut.typing.Union[Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return numberOfNodes(self) + 1  #53 (line in Coconut source)

    @_coconut_tco  #54 (line in Coconut source)
    def __ascii__(self: _coconut.typing.Union[Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]]) -> ASCII:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(asciiBinaryTree_)(self)  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_tuple_Branch(_coconut.typing.Tuple[_coconut.typing.Union['BinTree[_coconut_typevar_A_0]', '_coconut_never_type_BinTree'], 'BinTree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        pass  #32 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut_type_first_BinTree, _coconut_data_tuple_Branch[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('left', 'right')  #32 (line in Coconut source)
        def __new__(cls, left: 'BinTree[_coconut_typevar_A_0]', right: 'BinTree[_coconut_typevar_A_0]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def left(self) -> 'BinTree[_coconut_typevar_A_0]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def right(self) -> 'BinTree[_coconut_typevar_A_0]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.NamedTuple("Branch", [("left", 'BinTree[_coconut_typevar_A_0]'), ("right", 'BinTree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Branch(_coconut_union_BinTree[_coconut_typevar_A_0], _coconut_data_fields_Branch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('left', 'right')  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        left: BinTree[_coconut_typevar_A_0]  #32 (line in Coconut source)
        right: BinTree[_coconut_typevar_A_0]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_tuple_Leaf(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        pass  #33 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut_type_first_BinTree, _coconut_data_tuple_Leaf[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('decoration',)  #33 (line in Coconut source)
        def __new__(cls, decoration: '_coconut_typevar_A_0'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def decoration(self) -> '_coconut_typevar_A_0':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("decoration", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Leaf(_coconut_union_BinTree[_coconut_typevar_A_0], _coconut_data_fields_Leaf[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('decoration',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        decoration: _coconut_typevar_A_0  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoration,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #33 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #33 (line in Coconut source)
        __iter_getitem__ = None  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoration',))  #33 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _coconut_never_type_BinTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Branch[_coconut.typing.Any], _coconut_data_tuple_Leaf[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #27 (line in Coconut source)
    BinTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_BinTree, Branch[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0]]  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_BinTree.__union_variants__ = (Branch, Leaf)  #27 (line in Coconut source)
    _coconut_union_BinTree.__union__ = _coconut_union_BinTree  #27 (line in Coconut source)
    BinTree = _coconut_union_BinTree  #27 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_type_first_BinTree_(_coconut.type_first['BinTree_']): pass  # pyright: ignore[reportMissingTypeArgument]  #58 (line in Coconut source)
@deriving(Ord, Read)  #57 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BinTree_'))  #58 (line in Coconut source)
class _coconut_union_BinTree_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #58 (line in Coconut source)
    """
    data BinTree' a b = Branch' (BinTree' a b) b (BinTree' a b) | Leaf' a
    -- a binary tree with values in its branches too
    """  #62 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_BinTree_[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BinTree_[_coconut.typing.Any, _coconut.typing.Any]]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Branch_', 'Leaf_')  #58 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __numberOfNodes__(self: _coconut.typing.Union[Branch_[_coconut_typevar_A_1, _coconut_typevar_B_3], Leaf_[_coconut_typevar_A_1, _coconut_typevar_B_3]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return _coconut_tail_call_of((numberOfNodes))(  #70 (line in Coconut source)
            (forgetNodeDecorations)(self))  #69 (line in Coconut source)


    def __numberOfLeaves__(self: _coconut.typing.Union[Branch_[_coconut_typevar_A_1, _coconut_typevar_B_3], Leaf_[_coconut_typevar_A_1, _coconut_typevar_B_3]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return numberOfNodes(self) + 1  #73 (line in Coconut source)


    # leaf :: BinTree ()

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_tuple_Branch_(_coconut.typing.Tuple['BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]', '_coconut_typevar_B_3', 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #63 (line in Coconut source)
        pass  #63 (line in Coconut source)
    class _coconut_data_fields_Branch_(_coconut_type_first_BinTree_, _coconut_data_tuple_Branch_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #63 (line in Coconut source)
        __match_args__ = ('left', 'decoration', 'right')  #63 (line in Coconut source)
        def __new__(cls, left: 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]', decoration: '_coconut_typevar_B_3', right: 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]'):  #63 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def left(self) -> 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def decoration(self) -> '_coconut_typevar_B_3':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def right(self) -> 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_Branch_(_coconut.NamedTuple("Branch_", [("left", 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]'), ("decoration", '_coconut_typevar_B_3'), ("right", 'BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class Branch_(_coconut_union_BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut_data_fields_Branch_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('left', 'decoration', 'right')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        left: BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]  #63 (line in Coconut source)
        decoration: _coconut_typevar_B_3  #63 (line in Coconut source)
        right: BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, decoration, right,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'decoration', 'right'))  #63 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_tuple_Leaf_(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #64 (line in Coconut source)
        pass  #64 (line in Coconut source)
    class _coconut_data_fields_Leaf_(_coconut_type_first_BinTree_, _coconut_data_tuple_Leaf_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #64 (line in Coconut source)
        __match_args__ = ('decoration',)  #64 (line in Coconut source)
        def __new__(cls, decoration: '_coconut_typevar_A_1') -> 'Leaf_[_coconut_typevar_A_1, _coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def decoration(self) -> '_coconut_typevar_A_1':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_Leaf_(_coconut.NamedTuple("Leaf_", [("decoration", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_3]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class Leaf_(_coconut_union_BinTree_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut_data_fields_Leaf_[_coconut_typevar_A_1, _coconut_typevar_B_3], _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('decoration',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        decoration: _coconut_typevar_A_1  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoration,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoration',))  #64 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    _coconut_never_type_BinTree_: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Branch_[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Leaf_[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #58 (line in Coconut source)
    BinTree_: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_BinTree_, Branch_[_coconut_typevar_A_1, _coconut_typevar_B_3], Leaf_[_coconut_typevar_A_1, _coconut_typevar_B_3]]  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_BinTree_.__union_variants__ = (Branch_, Leaf_)  #58 (line in Coconut source)
    _coconut_union_BinTree_.__union__ = _coconut_union_BinTree_  #58 (line in Coconut source)
    BinTree_ = _coconut_union_BinTree_  #58 (line in Coconut source)

leaf: BinTree[Unit] = Leaf(())  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def graft(tree: BinTree[BinTree[_coconut_typevar_A_2]]) -> BinTree[_coconut_typevar_A_2]:  #80 (line in Coconut source)
    """
    graft :: BinTree (BinTree a) -> BinTree a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(tree.__bind__)(ident)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graft)  #80 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #87 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #87 (line in Coconut source)
    def forgetNodeDecorations(tree: BinTree_[_coconut_typevar_A_3, _coconut_typevar_B_4]) -> BinTree[_coconut_typevar_A_3]:  #87 (line in Coconut source)
        """
    forgetNodeDecorations :: BinTree' a b -> BinTree a
    """  #87 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #87 (line in Coconut source)
            if _coconut.isinstance(tree, Branch_) or _coconut.isinstance(tree, Leaf_):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #87 (line in Coconut source)
        if _coconut.isinstance(tree, Branch_):  #92 (line in Coconut source)
            l = tree.left  #92 (line in Coconut source)
            r = tree.right  #92 (line in Coconut source)
            return Branch(forgetNodeDecorations(l), forgetNodeDecorations(r))  #92 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf_):  #93 (line in Coconut source)
            x = tree.decoration  #93 (line in Coconut source)
            return Leaf(x)  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    @_coconut_match_params('1 tree')  #87 (line in Coconut source)
    def forgetNodeDecorations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    forgetNodeDecorations :: BinTree' a b -> BinTree a
    """  #87 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Branch_):  #92 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Branch_, 'Branch_', 3)  #92 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_15[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_15[2]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_2 = True  #92 (line in Coconut source)
            if _coconut_match_check_2:  #92 (line in Coconut source)
                l = _coconut_match_set_name_l  #92 (line in Coconut source)
                r = _coconut_match_set_name_r  #92 (line in Coconut source)

                return Branch(forgetNodeDecorations(l), forgetNodeDecorations(r))  #92 (line in Coconut source)

        if not _coconut_match_check_2:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Leaf_):  #93 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Leaf_, 'Leaf_', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_2 = True  #93 (line in Coconut source)
            if _coconut_match_check_2:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return Leaf(x)  #93 (line in Coconut source)



        if _coconut_match_check_2 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def forgetNodeDecorations[A, B]', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def enumerateLeaves_(tree: BinTree[T.Any]) -> BinTree[int]:  #96 (line in Coconut source)
    """
    enumerateLeaves_ :: BinTree a -> BinTree Int
    -- with the leaves' numbers, from 0 at the left
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(enumerateLeaves(tree).__fmap__)(_coconut.operator.itemgetter((1)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateLeaves_)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

def enumerateLeaves(tree: BinTree[_coconut_typevar_A_4]) -> BinTree[(_coconut.typing.Tuple[_coconut_typevar_A_4, int])]:  #104 (line in Coconut source)
    """
    enumerateLeaves :: BinTree a -> BinTree (a, Int)
    """  #107 (line in Coconut source)
    return enumerateLeaves1_(tree)[1]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateLeaves)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)

def enumerateLeaves1_(tree: BinTree[_coconut_typevar_A_5]) -> (_coconut.typing.Tuple[int, BinTree[(_coconut.typing.Tuple[_coconut_typevar_A_5, int])]]):  #111 (line in Coconut source)
    """
    enumerateLeaves' :: BinTree a -> (Int, BinTree (a, Int))
    -- and how many there are
    """  #115 (line in Coconut source)
    return T.cast(T.Any, mapAccumL(lambda n, x: (n + 1, (x, n)), 0, tree))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateLeaves1_)  #111 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def toRoseTree(tree: BinTree[_coconut_typevar_A_6]) -> Node[Maybe[_coconut_typevar_A_6]]:  #119 (line in Coconut source)
        """
    toRoseTree :: BinTree a -> Tree (Maybe a)
    """  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(tree, Branch) or _coconut.isinstance(tree, Leaf):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #119 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #124 (line in Coconut source)
            l = tree.left  #124 (line in Coconut source)
            r = tree.right  #124 (line in Coconut source)
            return Node(nothing, [toRoseTree(l), toRoseTree(r)])  #124 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #125 (line in Coconut source)
            x = tree.decoration  #125 (line in Coconut source)
            return Node(Just(x), [])  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 tree')  #119 (line in Coconut source)
    def toRoseTree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    toRoseTree :: BinTree a -> Tree (Maybe a)
    """  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Branch):  #124 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Branch, 'Branch', 2)  #124 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_19[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_19[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                l = _coconut_match_set_name_l  #124 (line in Coconut source)
                r = _coconut_match_set_name_r  #124 (line in Coconut source)

                return _coconut_tail_call_of(Node)(nothing, [toRoseTree(l), toRoseTree(r)])  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Leaf):  #125 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Leaf, 'Leaf', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)

                return _coconut_tail_call_of(Node)(Just(x), [])  #125 (line in Coconut source)



        if _coconut_match_check_3 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRoseTree[A]', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #128 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def toRoseTree_(tree: BinTree_[_coconut_typevar_A_7, _coconut_typevar_B_5]) -> Node[Either[_coconut_typevar_B_5, _coconut_typevar_A_7]]:  #128 (line in Coconut source)
        """
    toRoseTree' :: BinTree' a b -> Tree (Either b a)
    """  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(tree, Branch_) or _coconut.isinstance(tree, Leaf_):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #128 (line in Coconut source)
        if _coconut.isinstance(tree, Branch_):  #133 (line in Coconut source)
            l = tree.left  #133 (line in Coconut source)
            _coconut_case_x_0 = tree.decoration  #133 (line in Coconut source)
            r = tree.right  #133 (line in Coconut source)
            return Node(Left(_coconut_case_x_0), [toRoseTree_(l), toRoseTree_(r)])  #133 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf_):  #134 (line in Coconut source)
            _coconut_case_x_1 = tree.decoration  #134 (line in Coconut source)
            return Node(Right(_coconut_case_x_1), [])  #134 (line in Coconut source)


        # Parentheses:


        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 tree')  #128 (line in Coconut source)
    def toRoseTree_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    toRoseTree' :: BinTree' a b -> Tree (Either b a)
    """  #128 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_4:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Branch_):  #133 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Branch_, 'Branch_', 3)  #133 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_23[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[1]  #133 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_23[2]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_4 = True  #133 (line in Coconut source)
            if _coconut_match_check_4:  #133 (line in Coconut source)
                l = _coconut_match_set_name_l  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)
                r = _coconut_match_set_name_r  #133 (line in Coconut source)

                return _coconut_tail_call_of(Node)(Left(x), [toRoseTree_(l), toRoseTree_(r)])  #133 (line in Coconut source)

        if not _coconut_match_check_4:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Leaf_):  #134 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Leaf_, 'Leaf_', 1)  #134 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_4 = True  #134 (line in Coconut source)
            if _coconut_match_check_4:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return _coconut_tail_call_of(Node)(Right(x), [])  #134 (line in Coconut source)






        if _coconut_match_check_4 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRoseTree_[A, B]', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




@deriving(Ord, Read)  #140 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Paren'))  #141 (line in Coconut source)
class _coconut_union_Paren(_coconut.union_base):  #141 (line in Coconut source)
    """
    data Paren = LeftParen | RightParen
    """  #144 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftParen], _coconut.typing.Type[RightParen]], ...]]'  #141 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Paren]]'  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        _coconut_union_variants = ('LeftParen', 'RightParen')  #141 (line in Coconut source)
class LeftParen(_coconut_union_Paren, _coconut.collections.namedtuple("LeftParen", ()), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ()  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)

class RightParen(_coconut_union_Paren, _coconut.collections.namedtuple("RightParen", ()), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ()  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)



if TYPE_CHECKING:  #141 (line in Coconut source)
    Paren: _coconut.typing.TypeAlias = LeftParen | RightParen  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    _coconut_union_Paren.__union_variants__ = (LeftParen, RightParen)  #141 (line in Coconut source)
    _coconut_union_Paren.__union__ = _coconut_union_Paren  #141 (line in Coconut source)
    Paren = _coconut_union_Paren  #141 (line in Coconut source)

if TYPE_CHECKING:  #149 (line in Coconut source)
    Parens = _coconut.TypeAliasType("Parens", 'T.Tuple[Paren, ...]')  # type: _coconut.typing.TypeAlias  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    Parens = _coconut_type_alias('Parens', 'T.Tuple[Paren, ...]', _coconut.globals())  #149 (line in Coconut source)



def parenthesesToString(parens: _coconut.typing.Iterable[Paren]) -> str:  #152 (line in Coconut source)
    """
    parenthesesToString :: [Paren] -> String
    """  #155 (line in Coconut source)
    return "".join(["(" if (_coconut.isinstance)(paren, LeftParen) else ")" for paren in parens])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parenthesesToString)  #152 (line in Coconut source)


def stringToParentheses(s: str) -> Parens:  #159 (line in Coconut source)
    """
    stringToParentheses :: String -> [Paren]
    """  #162 (line in Coconut source)
    return (  #163 (line in Coconut source)
        (tuple)(  #166 (line in Coconut source)
        (map)(_to_paren, s)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringToParentheses)  #159 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _to_paren(c: str) -> Paren:  #170 (line in Coconut source)

        if c == "(":  #172 (line in Coconut source)
            return LeftParen()  #172 (line in Coconut source)
        if c == ")":  #173 (line in Coconut source)
            return RightParen()  #173 (line in Coconut source)
        return error("stringToParentheses: invalid character")  #174 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('1 c', {"c": 'str', "return": 'Paren'})  #170 (line in Coconut source)
    def _to_paren(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_5:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                if _coconut_match_args[0] == "(":  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_5 = True  #172 (line in Coconut source)
            if _coconut_match_check_5:  #172 (line in Coconut source)

                return LeftParen()  #172 (line in Coconut source)

        if not _coconut_match_check_5:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                if _coconut_match_args[0] == ")":  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_5 = True  #173 (line in Coconut source)
            if _coconut_match_check_5:  #173 (line in Coconut source)

                return RightParen()  #173 (line in Coconut source)

        if not _coconut_match_check_5:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_5 = True  #174 (line in Coconut source)
            if _coconut_match_check_5:  #174 (line in Coconut source)

                return _coconut_tail_call_of(error)("stringToParentheses: invalid character")  #174 (line in Coconut source)



        if _coconut_match_check_5 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_paren', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




def forestToNestedParentheses(forest: Forest) -> Parens:  #177 (line in Coconut source)
    """
    forestToNestedParentheses :: Forest a -> [Paren]
    """  #180 (line in Coconut source)
    return tuple(  #181 (line in Coconut source)
        (paren  #182 (line in Coconut source)
        for tree in forest  #183 (line in Coconut source)
        for paren in (  #184 (line in Coconut source)
            LeftParen(),  #185 (line in Coconut source)
            *forestToNestedParentheses(tree.subForest),  #186 (line in Coconut source)
            RightParen())))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forestToNestedParentheses)  #177 (line in Coconut source)


def forestToBinaryTree(forest: Forest) -> BinTree[Unit]:  #192 (line in Coconut source)
    """
    forestToBinaryTree :: Forest a -> BinTree ()
    -- whose branches have a tree's children to the left, and the trees after it to the right
    """  #196 (line in Coconut source)
    return reduce(  #197 (line in Coconut source)
        lambda after, tree: Branch(forestToBinaryTree(tree.subForest), after),  #198 (line in Coconut source)
        reversed(forest),  #199 (line in Coconut source)
        leaf)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forestToBinaryTree)  #192 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def nestedParenthesesToForest(parens: _coconut.typing.Iterable[Paren]) -> Maybe[T.List[Node[Unit]]]:  #204 (line in Coconut source)
    """
    nestedParenthesesToForest :: [Paren] -> Maybe (Forest ())
    -- Nothing if they don't match
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_grown)(tuple(parens), ([], None))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParenthesesToForest)  #204 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def _grown(parens: Parens, stack: T.Any) -> Maybe[T.List[Node[Unit]]]:  #212 (line in Coconut source)
        """Reads parentheses, with the trees so far where we are and in each place around it."""  #212 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parens,)))  #215 (line in Coconut source)
        _coconut_case_item_0 = parens  #215 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #215 (line in Coconut source)
        _coconut_case_item_1 = stack  #215 (line in Coconut source)
        if _coconut.bool():  #215 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #215 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #215 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #215 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #215 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            assert _coconut_case_item_2 is None  #215 (line in Coconut source)
            _coconut_case_trees_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            return Just(_coconut_case_trees_0)  #215 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parens,)))  #216 (line in Coconut source)
        if _coconut.isinstance(parens, _coconut.abc.Sequence) and not _coconut.isinstance(parens, (_coconut.str, _coconut.bytes)) and _coconut.len(parens) >= 1 and _coconut.bool():  #216 (line in Coconut source)
            _coconut_case_item_3 = parens[0]  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, LeftParen)  #216 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(parens)[1:]  #216 (line in Coconut source)
            return _grown(_coconut_case_rest_0, ([], stack))  #216 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parens,)))  #217 (line in Coconut source)
        _coconut_case_item_4 = parens  #217 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #217 (line in Coconut source)
        _coconut_case_item_5 = stack  #217 (line in Coconut source)
        if _coconut.bool():  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #217 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #217 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, RightParen)  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #217 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #217 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #217 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #217 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(_coconut_case_item_4)[1:]  #217 (line in Coconut source)
            _coconut_case_trees_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            around = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            outer = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            return _grown(  #217 (line in Coconut source)
                _coconut_case_rest_1, (around + [Node((), _coconut_case_trees_1),], outer))  #218 (line in Coconut source)
        return nothing  #220 (line in Coconut source)


else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('1 parens, stack', {"parens": 'Parens', "stack": 'T.Any', "return": 'Maybe[T.List[Node[Unit]]]'})  #212 (line in Coconut source)
    def _grown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """Reads parentheses, with the trees so far where we are and in each place around it."""  #212 (line in Coconut source)
        while True:  #212 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #212 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
            if not _coconut_match_check_6:  #215 (line in Coconut source)
                if not TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #215 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #215 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #215 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #215 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[1]  #215 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 0) and ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2) and (_coconut_match_temp_27[1] is None):  #215 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_27[0]  #215 (line in Coconut source)
                            if not _coconut_match_kwargs:  #215 (line in Coconut source)
                                _coconut_match_check_6 = True  #215 (line in Coconut source)
                    if _coconut_match_check_6:  #215 (line in Coconut source)
                        trees = _coconut_match_set_name_trees  #215 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #215 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), (trees, None))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(trees)  #215 (line in Coconut source)

            if not _coconut_match_check_6:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #216 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #216 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) >= 1):  #216 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_28[0]  #216 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_29  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, LeftParen):  #216 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, LeftParen, 'LeftParen', 0)  #216 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut.tuple(_coconut_match_temp_28)[1:]  #216 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_32  #216 (line in Coconut source)
                                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                                    _coconut_match_check_6 = True  #216 (line in Coconut source)
                if _coconut_match_check_6:  #216 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #216 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #216 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #216 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((LeftParen(),) + rest, stack)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                    try:  #216 (line in Coconut source)
                        _coconut_tre_check_0 = _grown is _coconut_recursive_func_0  #216 (line in Coconut source)
                    except _coconut.NameError:  #216 (line in Coconut source)
                        _coconut_tre_check_0 = False  #216 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #216 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (rest, ([], stack),), {}  #216 (line in Coconut source)
                        continue  #216 (line in Coconut source)
                    else:  #216 (line in Coconut source)
                        return _coconut_tail_call_of(_grown)(rest, ([], stack))  #216 (line in Coconut source)


            if not _coconut_match_check_6:  #217 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #217 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[0]  #217 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[1]  #217 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) >= 1) and ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #217 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_33[0]  #217 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_34[0]  #217 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_34[1]  #217 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_35, RightParen)) and ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #217 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, RightParen, 'RightParen', 0)  #217 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut.tuple(_coconut_match_temp_33)[1:]  #217 (line in Coconut source)
                                _coconut_match_set_name_around = _coconut_match_temp_36[0]  #217 (line in Coconut source)
                                _coconut_match_set_name_outer = _coconut_match_temp_36[1]  #217 (line in Coconut source)
                                if _coconut_match_temp_37 is not None:  #217 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_38  #217 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                        _coconut_match_check_6 = True  #217 (line in Coconut source)
                    if _coconut_match_check_6:  #217 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #217 (line in Coconut source)
                        trees = _coconut_match_set_name_trees  #217 (line in Coconut source)
                        around = _coconut_match_set_name_around  #217 (line in Coconut source)
                        outer = _coconut_match_set_name_outer  #217 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #217 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((RightParen(),) + rest, (trees, (around, outer)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)

                        try:  #217 (line in Coconut source)
                            _coconut_tre_check_0 = _grown is _coconut_recursive_func_0  #217 (line in Coconut source)
                        except _coconut.NameError:  #217 (line in Coconut source)
                            _coconut_tre_check_0 = False  #217 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #217 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #217 (line in Coconut source)
                                rest, (around + [Node((), trees),], outer),), {}  #218 (line in Coconut source)
                            continue  #217 (line in Coconut source)
                        else:  #217 (line in Coconut source)
                            return _coconut_tail_call_of(_grown)(  #217 (line in Coconut source)
                                rest, (around + [Node((), trees),], outer))  #218 (line in Coconut source)


            if not _coconut_match_check_6:  #220 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
                if _coconut_match_args_len == 2:  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_6 = True  #220 (line in Coconut source)
                if _coconut_match_check_6:  #220 (line in Coconut source)

                    return nothing  #220 (line in Coconut source)



            if _coconut_match_check_6 is False:  #212 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _grown', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)
            return None  #212 (line in Coconut source)

    _coconut_recursive_func_0 = _grown  #212 (line in Coconut source)



@_coconut_tco  #223 (line in Coconut source)
def nestedParenthesesToForestUnsafe(parens: _coconut.typing.Iterable[Paren]) -> T.List[Node[Unit]]:  #223 (line in Coconut source)
    """
    nestedParenthesesToForestUnsafe :: [Paren] -> Forest ()
    """  #226 (line in Coconut source)
    _coconut_case_match_to_1 = nestedParenthesesToForest(parens)  #227 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_match_set_name_forest = _coconut.unmatched  #228 (line in Coconut source)
        forest = _coconut.unmatched  #228 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #228 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #228 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_match_temp_39[0]  #228 (line in Coconut source)
            _coconut_case_match_check_1 = True  #228 (line in Coconut source)
    if _coconut_case_match_check_1:  #228 (line in Coconut source)
        forest = _coconut_match_set_name_forest  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #228 (line in Coconut source)
        return forest  #228 (line in Coconut source)
    return _coconut_tail_call_of(error)("nestedParenthesesToForestUnsafe: the parentheses don't match")  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParenthesesToForestUnsafe)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def nestedParenthesesToBinaryTree(parens: _coconut.typing.Iterable[Paren]) -> Maybe[BinTree[Unit]]:  #232 (line in Coconut source)
    """
    nestedParenthesesToBinaryTree :: [Paren] -> Maybe (BinTree ())
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(nestedParenthesesToForest(parens).__fmap__)(forestToBinaryTree)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParenthesesToBinaryTree)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def nestedParenthesesToBinaryTreeUnsafe(parens: _coconut.typing.Iterable[Paren]) -> BinTree[Unit]:  #239 (line in Coconut source)
    """
    nestedParenthesesToBinaryTreeUnsafe :: [Paren] -> BinTree ()
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of((forestToBinaryTree))(  #243 (line in Coconut source)
        (nestedParenthesesToForestUnsafe)(parens))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParenthesesToBinaryTreeUnsafe)  #239 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    def binaryTreeToNestedParentheses(tree: BinTree[T.Any]) -> Parens:  #250 (line in Coconut source)
        """
    binaryTreeToNestedParentheses :: BinTree a -> [Paren]
    """  #250 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #250 (line in Coconut source)
            if _coconut.isinstance(tree, Branch) or _coconut.isinstance(tree, Leaf):  #250 (line in Coconut source)
                pass  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #250 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #255 (line in Coconut source)
            l = tree.left  #256 (line in Coconut source)
            r = tree.right  #256 (line in Coconut source)
            return (LeftParen(),  #256 (line in Coconut source)
                *binaryTreeToNestedParentheses(l),  #257 (line in Coconut source)
                RightParen(),  #258 (line in Coconut source)
                *binaryTreeToNestedParentheses(r))  #259 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #261 (line in Coconut source)
            return ()  #261 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'BinTree[T.Any]', "return": 'Parens'})  #250 (line in Coconut source)
    def binaryTreeToNestedParentheses(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    binaryTreeToNestedParentheses :: BinTree a -> [Paren]
    """  #250 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_7:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Branch):  #255 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Branch, 'Branch', 2)  #255 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_41[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_41[1]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_7 = True  #255 (line in Coconut source)
            if _coconut_match_check_7:  #255 (line in Coconut source)
                l = _coconut_match_set_name_l  #255 (line in Coconut source)
                r = _coconut_match_set_name_r  #255 (line in Coconut source)

                return (LeftParen(),  #256 (line in Coconut source)
                    *binaryTreeToNestedParentheses(l),  #257 (line in Coconut source)
                    RightParen(),  #258 (line in Coconut source)
                    *binaryTreeToNestedParentheses(r))  #259 (line in Coconut source)

        if not _coconut_match_check_7:  #261 (line in Coconut source)
            if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Leaf):  #261 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Leaf, 'Leaf', 1)  #261 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_7 = True  #261 (line in Coconut source)
            if _coconut_match_check_7:  #261 (line in Coconut source)

                return ()  #261 (line in Coconut source)



        if _coconut_match_check_7 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def binaryTreeToNestedParentheses', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    def binaryTreeToForest(tree: BinTree[T.Any]) -> T.List[Node[Unit]]:  #264 (line in Coconut source)
        """
    binaryTreeToForest :: BinTree a -> Forest ()
    """  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(tree, Branch) or _coconut.isinstance(tree, Leaf):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #264 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #269 (line in Coconut source)
            l = tree.left  #269 (line in Coconut source)
            r = tree.right  #269 (line in Coconut source)
            return [Node((), binaryTreeToForest(l)), *binaryTreeToForest(r)]  #269 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #270 (line in Coconut source)
            return []  #270 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'BinTree[T.Any]', "return": 'T.List[Node[Unit]]'})  #264 (line in Coconut source)
    def binaryTreeToForest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """
    binaryTreeToForest :: BinTree a -> Forest ()
    """  #264 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_8:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Branch):  #269 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, Branch, 'Branch', 2)  #269 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_45[0]  #269 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_45[1]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_8 = True  #269 (line in Coconut source)
            if _coconut_match_check_8:  #269 (line in Coconut source)
                l = _coconut_match_set_name_l  #269 (line in Coconut source)
                r = _coconut_match_set_name_r  #269 (line in Coconut source)

                return [Node((), binaryTreeToForest(l)), *binaryTreeToForest(r)]  #269 (line in Coconut source)

        if not _coconut_match_check_8:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Leaf):  #270 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, Leaf, 'Leaf', 1)  #270 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_8 = True  #270 (line in Coconut source)
            if _coconut_match_check_8:  #270 (line in Coconut source)

                return []  #270 (line in Coconut source)



        if _coconut_match_check_8 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def binaryTreeToForest', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




@_coconut_tco  #273 (line in Coconut source)
def nestedParentheses(n: int) -> T.List[Parens]:  #273 (line in Coconut source)
    """
    nestedParentheses :: Int -> [[Paren]]
    -- every way to nest n pairs, from ()()() to ((()))
    """  #277 (line in Coconut source)
    if n >= 0:  #278 (line in Coconut source)
        return _coconut_tail_call_of(_nested)(n, 0)  #278 (line in Coconut source)
    return []  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestedParentheses)  #273 (line in Coconut source)


def _nested(left: int, depth: int) -> T.List[Parens]:  #281 (line in Coconut source)
    return [  #282 (line in Coconut source)
        *((RightParen(), *rest) for rest in (_nested(left, depth - 1) if depth else [])), *(  #283 (line in Coconut source)
            (LeftParen(), *rest)  #285 (line in Coconut source)
            for rest in (_nested(left - 1, depth + 1) if left else []))  #286 (line in Coconut source)
        ] if left or depth else [(),]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #281 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def nthNestedParentheses(n: int, index: int) -> Parens:  #291 (line in Coconut source)
    """
    nthNestedParentheses :: Int -> Integer -> [Paren]
    -- one of nestedParentheses, counted from 1
    """  #295 (line in Coconut source)
    if 1 <= index <= countNestedParentheses(n):  #296 (line in Coconut source)
        return _coconut_tail_call_of(_nth)(n, 0, index, ())  #296 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #296 (line in Coconut source)
        "nthNestedParentheses: index out of range")  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nthNestedParentheses)  #291 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _nth(left: int, depth: int, index: int, parens: Parens) -> Parens:  #301 (line in Coconut source)
    while True:  #301 (line in Coconut source)
        if not left and not depth:  #302 (line in Coconut source)
            return parens  #303 (line in Coconut source)
        # (paths from here to the end are, backwards, those that never go below where they start)
        closing = catalanTriangle(left + depth - 1, left) if depth else 0  #305 (line in Coconut source)
        if index <= closing:  #308 (line in Coconut source)
            try:  #307 (line in Coconut source)
                _coconut_tre_check_0 = _nth is _coconut_recursive_func_1  #307 (line in Coconut source)
            except _coconut.NameError:  #307 (line in Coconut source)
                _coconut_tre_check_0 = False  #307 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #307 (line in Coconut source)
                (left, depth, index, parens,) = (left, depth - 1, index, (*parens, RightParen()),)  #307 (line in Coconut source)
                continue  #307 (line in Coconut source)
            else:  #307 (line in Coconut source)
                return _coconut_tail_call_of(_nth)(left, depth - 1, index, (*parens, RightParen()))  #307 (line in Coconut source)
        try:  #309 (line in Coconut source)
            _coconut_tre_check_0 = _nth is _coconut_recursive_func_1  #309 (line in Coconut source)
        except _coconut.NameError:  #309 (line in Coconut source)
            _coconut_tre_check_0 = False  #309 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #309 (line in Coconut source)
            (left, depth, index, parens,) = (left - 1, depth + 1, index - closing, (*parens, LeftParen()),)  #309 (line in Coconut source)
            continue  #309 (line in Coconut source)
        else:  #309 (line in Coconut source)
            return _coconut_tail_call_of(_nth)(left - 1, depth + 1, index - closing, (*parens, LeftParen()))  #309 (line in Coconut source)
        return None  #301 (line in Coconut source)



_coconut_recursive_func_1 = _nth  #301 (line in Coconut source)
# countNestedParentheses :: Int -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nth)  #301 (line in Coconut source)


countNestedParentheses = catalan  #314 (line in Coconut source)


def randomNestedParentheses(n: int, g: T.Any) -> (_coconut.typing.Tuple[Parens, T.Any]):  #317 (line in Coconut source)
    """
    randomNestedParentheses :: RandomGen g => Int -> g -> ([Paren], g)
    -- in which every way to nest them is equally likely
    """  #321 (line in Coconut source)
    _coconut_where_index_0, _coconut_where_rest_0 = randomR((1, countNestedParentheses(n)), g)  #323 (line in Coconut source)


    # Trees:


    return (nthNestedParentheses(n, _coconut_where_index_0), _coconut_where_rest_0)  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomNestedParentheses)  #317 (line in Coconut source)


def binaryTrees(n: int) -> T.List[BinTree[Unit]]:  #329 (line in Coconut source)
    """
    binaryTrees :: Int -> [BinTree ()]
    -- all of those with n branches
    """  #333 (line in Coconut source)
    return [  #334 (line in Coconut source)
        Branch(l, r)  #335 (line in Coconut source)
        for i in range(n)  #336 (line in Coconut source)
        for l in binaryTrees(i)  #337 (line in Coconut source)
        for r in binaryTrees(n - 1 - i)  #338 (line in Coconut source)
        ] if n else [leaf,]  #339 (line in Coconut source)


# countBinaryTrees :: Int -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(binaryTrees)  #329 (line in Coconut source)


countBinaryTrees = catalan  #343 (line in Coconut source)


def randomBinaryTree(n: int, g: T.Any) -> (_coconut.typing.Tuple[BinTree[Unit], T.Any]):  #346 (line in Coconut source)
    """
    randomBinaryTree :: RandomGen g => Int -> g -> (BinTree (), g)
    """  #349 (line in Coconut source)
    _coconut_where_parens_0, _coconut_where_rest_1 = randomNestedParentheses(n, g)  #351 (line in Coconut source)


    return (nestedParenthesesToBinaryTreeUnsafe(_coconut_where_parens_0), _coconut_where_rest_1)  #350 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomBinaryTree)  #346 (line in Coconut source)


def asciiBinaryTree_(tree: BinTree[T.Any]) -> ASCII:  #354 (line in Coconut source)
    """
    asciiBinaryTree_ :: BinTree a -> ASCII
    """  #357 (line in Coconut source)
    return _drawn(tree)[0]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiBinaryTree_)  #354 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    def _drawn(tree: BinTree[T.Any]) -> (_coconut.typing.Tuple[ASCII, int]):  #361 (line in Coconut source)
        """A picture of a tree, and between which columns its root is."""  #361 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #361 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #361 (line in Coconut source)
                pass  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #361 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #364 (line in Coconut source)
            return (asciiFromLines([]), 0)  #364 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #365 (line in Coconut source)
            l = tree.left  #365 (line in Coconut source)
            r = tree.right  #365 (line in Coconut source)
            (below1, at1), (below2, at2) = _drawn(l), _drawn(r)  #366 (line in Coconut source)
            apart = below1.asciiSize[0] - at1 + at2  #367 (line in Coconut source)
            half = max(1, (apart + 2) // 2)  #368 (line in Coconut source)
            lines = [  #369 (line in Coconut source)
                " " * (at1 + half - i) + "/" + "  " * (i - 1) + "\\"  #370 (line in Coconut source)
                for i in range(1, half + 1)]  #371 (line in Coconut source)
            spaces = asciiFromLines([" " * (2 * half - apart),])  #373 (line in Coconut source)
            below = (  #374 (line in Coconut source)
                [hCatTop([below1, spaces, below2]),]  #375 (line in Coconut source)
                if (below1.asciiLines or below2.asciiLines)  #376 (line in Coconut source)
                else [])  #377 (line in Coconut source)
            return (vCatWith(HLeft(), VSepEmpty(), [asciiFromLines(lines), *below]), at1 + half)  #379 (line in Coconut source)


        raise _coconut.NotImplementedError  #361 (line in Coconut source)
else:  #361 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'BinTree[T.Any]', "return": '(_coconut.typing.Tuple[ASCII, int])'})  #361 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)
        """A picture of a tree, and between which columns its root is."""  #361 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        if not _coconut_match_check_9:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Leaf):  #364 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, Leaf, 'Leaf', 1)  #364 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_9 = True  #364 (line in Coconut source)
            if _coconut_match_check_9:  #364 (line in Coconut source)

                return (asciiFromLines([]), 0)  #364 (line in Coconut source)

        if not _coconut_match_check_9:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Branch):  #365 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, Branch, 'Branch', 2)  #365 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_51[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_51[1]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_9 = True  #365 (line in Coconut source)
            if _coconut_match_check_9:  #365 (line in Coconut source)
                l = _coconut_match_set_name_l  #365 (line in Coconut source)
                r = _coconut_match_set_name_r  #365 (line in Coconut source)

                (below1, at1), (below2, at2) = _drawn(l), _drawn(r)  #366 (line in Coconut source)
                apart = below1.asciiSize[0] - at1 + at2  #367 (line in Coconut source)
                half = max(1, (apart + 2) // 2)  #368 (line in Coconut source)
                lines = [  #369 (line in Coconut source)
                    " " * (at1 + half - i) + "/" + "  " * (i - 1) + "\\"  #370 (line in Coconut source)
                    for i in range(1, half + 1)]  #371 (line in Coconut source)
                spaces = asciiFromLines([" " * (2 * half - apart),])  #373 (line in Coconut source)
                below = (  #374 (line in Coconut source)
                    [hCatTop([below1, spaces, below2]),]  #375 (line in Coconut source)
                    if (below1.asciiLines or below2.asciiLines)  #376 (line in Coconut source)
                    else [])  #377 (line in Coconut source)
                return (vCatWith(HLeft(), VSepEmpty(), [asciiFromLines(lines), *below]), at1 + half)  #379 (line in Coconut source)



        if _coconut_match_check_9 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




__all__ = [  #382 (line in Coconut source)
    "BinTree",  #383 (line in Coconut source)
    "Branch",  #384 (line in Coconut source)
    "Leaf",  #385 (line in Coconut source)
    "BinTree_",  #386 (line in Coconut source)
    "Branch_",  #387 (line in Coconut source)
    "Leaf_",  #388 (line in Coconut source)
    "leaf",  #389 (line in Coconut source)
    "graft",  #390 (line in Coconut source)
    "forgetNodeDecorations",  #391 (line in Coconut source)
    "numberOfNodes",  #392 (line in Coconut source)
    "numberOfLeaves",  #393 (line in Coconut source)
    "enumerateLeaves_",  #394 (line in Coconut source)
    "enumerateLeaves",  #395 (line in Coconut source)
    "enumerateLeaves1_",  #396 (line in Coconut source)
    "toRoseTree",  #397 (line in Coconut source)
    "toRoseTree_",  #398 (line in Coconut source)
    "Paren",  #399 (line in Coconut source)
    "LeftParen",  #400 (line in Coconut source)
    "RightParen",  #401 (line in Coconut source)
    "parenthesesToString",  #402 (line in Coconut source)
    "stringToParentheses",  #403 (line in Coconut source)
    "forestToNestedParentheses",  #404 (line in Coconut source)
    "forestToBinaryTree",  #405 (line in Coconut source)
    "nestedParenthesesToForest",  #406 (line in Coconut source)
    "nestedParenthesesToForestUnsafe",  #407 (line in Coconut source)
    "nestedParenthesesToBinaryTree",  #408 (line in Coconut source)
    "nestedParenthesesToBinaryTreeUnsafe",  #409 (line in Coconut source)
    "binaryTreeToNestedParentheses",  #410 (line in Coconut source)
    "binaryTreeToForest",  #411 (line in Coconut source)
    "nestedParentheses",  #412 (line in Coconut source)
    "nthNestedParentheses",  #413 (line in Coconut source)
    "countNestedParentheses",  #414 (line in Coconut source)
    "randomNestedParentheses",  #415 (line in Coconut source)
    "binaryTrees",  #416 (line in Coconut source)
    "countBinaryTrees",  #417 (line in Coconut source)
    "randomBinaryTree",  #418 (line in Coconut source)
    "asciiBinaryTree_"]  #419 (line in Coconut source)
