#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cfe952e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Falsify/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Falsify.Tree: binary trees.

    from prelude.Data.Falsify.Tree import Tree, Leaf, Branch
    import prelude.Data.Falsify.Tree as Tree
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.deriving import Foldable  #11 (line in Coconut source)
from prelude.base.deriving import Functor  #11 (line in Coconut source)
from prelude.base.deriving import Traversable  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.Data.Tree import Node as _Node  #12 (line in Coconut source)
from prelude.Data.Tree import Tree as _Rose  #12 (line in Coconut source)
from prelude.Data.Tree import drawTree as _drawTree  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_type_first_Tree(_coconut.type_first['Tree']): pass  # pyright: ignore[reportMissingTypeArgument]  #16 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #15 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Tree'))  #16 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Tree a = Leaf | Branch a (Tree a) (Tree a)
    """  #19 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Branch')  #16 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_tuple_Branch(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Tree[_coconut_typevar_A_0]', 'Tree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        pass  #21 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut_type_first_Tree, _coconut_data_tuple_Branch[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('value', 'left', 'right')  #21 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', left: 'Tree[_coconut_typevar_A_0]', right: 'Tree[_coconut_typevar_A_0]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.NamedTuple("Branch", [("value", '_coconut_typevar_A_0'), ("left", 'Tree[_coconut_typevar_A_0]'), ("right", 'Tree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Branch(_coconut_union_Tree[_coconut_typevar_A_0], _coconut_data_fields_Branch[_coconut_typevar_A_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('value', 'left', 'right')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        value: _coconut_typevar_A_0  #21 (line in Coconut source)
        left: Tree[_coconut_typevar_A_0]  #21 (line in Coconut source)
        right: Tree[_coconut_typevar_A_0]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, left, right,) = _coconut.data_field_getters(3)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'left', 'right'))  #21 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    _coconut_never_type_Tree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Branch[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #16 (line in Coconut source)
    Tree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Tree, Leaf[_coconut_typevar_A_0], Branch[_coconut_typevar_A_0]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Branch)  #16 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #16 (line in Coconut source)
    Tree = _coconut_union_Tree  #16 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    def size(t: Tree[T.Any]) -> int:  #24 (line in Coconut source)
        """
    size :: Tree a -> Word
    """  #24 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
            if _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Branch):  #24 (line in Coconut source)
                pass  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(t)  #24 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #29 (line in Coconut source)
            return 0  #29 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #30 (line in Coconut source)
            l = t.left  #30 (line in Coconut source)
            r = t.right  #30 (line in Coconut source)
            return 1 + size(l) + size(r)  #30 (line in Coconut source)


        raise _coconut.NotImplementedError  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Tree[T.Any]', "return": 'int'})  #24 (line in Coconut source)
    def size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    size :: Tree a -> Word
    """  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf):  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Leaf, 'Leaf', 0)  #29 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)

                return 0  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch):  #30 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  #30 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_3[1]  #30 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3[2]  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                l = _coconut_match_set_name_l  #30 (line in Coconut source)
                r = _coconut_match_set_name_r  #30 (line in Coconut source)

                return 1 + size(l) + size(r)  #30 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




def weight(t: Tree[T.Any]) -> int:  #33 (line in Coconut source)
    """
    weight :: Tree a -> Word
    -- one more than its size
    """  #37 (line in Coconut source)
    return size(t) + 1  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weight)  #33 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    def height(t: Tree[T.Any]) -> int:  #41 (line in Coconut source)
        """
    height :: Tree a -> Word
    -- how many elements there are on the longest way down
    """  #41 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #41 (line in Coconut source)
            if _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Branch):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(t)  #41 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #47 (line in Coconut source)
            return 0  #47 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #48 (line in Coconut source)
            l = t.left  #48 (line in Coconut source)
            r = t.right  #48 (line in Coconut source)
            return 1 + max(height(l), height(r))  #48 (line in Coconut source)


        raise _coconut.NotImplementedError  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Tree[T.Any]', "return": 'int'})  #41 (line in Coconut source)
    def height(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    height :: Tree a -> Word
    -- how many elements there are on the longest way down
    """  #41 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_1:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Leaf):  #47 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Leaf, 'Leaf', 0)  #47 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)

                return 0  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Branch):  #48 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Branch, 'Branch', 3)  #48 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_7[1]  #48 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_7[2]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                l = _coconut_match_set_name_l  #48 (line in Coconut source)
                r = _coconut_match_set_name_r  #48 (line in Coconut source)

                return 1 + max(height(l), height(r))  #48 (line in Coconut source)



        if _coconut_match_check_1 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def height', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def lookup(key: T.Any, t: Tree[T.Any]) -> Maybe[T.Any]:  #51 (line in Coconut source)
        """
    lookup :: Ord a => a -> Tree (a, b) -> Maybe b
    -- in a binary search tree of keys and values
    """  #51 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #51 (line in Coconut source)
            if _coconut.isinstance(t, Leaf):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            elif _coconut.isinstance(t, Branch):  #51 (line in Coconut source)
                _coconut.match_unhandled(t)  #51 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = t[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(t)  #51 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #57 (line in Coconut source)
            return nothing  #57 (line in Coconut source)
        if _coconut.isinstance(t, Branch) and _coconut.isinstance(t.value, _coconut.abc.Sequence) and not _coconut.isinstance(t.value, (_coconut.str, _coconut.bytes)) and _coconut.len(t.value) == 2 and _coconut.bool():  #58 (line in Coconut source)
            k = t.value[0]  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            x = t.value[1]  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            l = t.left  #59 (line in Coconut source)
            r = t.right  #59 (line in Coconut source)
            return (lookup(key, l) if key < k else lookup(key, r) if k < key else Just(x))  #59 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('2 key, t', {"key": 'T.Any', "t": 'Tree[T.Any]', "return": 'Maybe[T.Any]'})  #51 (line in Coconut source)
    def lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    lookup :: Ord a => a -> Tree (a, b) -> Maybe b
    -- in a binary search tree of keys and values
    """  #51 (line in Coconut source)
        while True:  #51 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            if not _coconut_match_check_2:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Leaf):  #57 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Leaf, 'Leaf', 0)  #57 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_2 = True  #57 (line in Coconut source)
                if _coconut_match_check_2:  #57 (line in Coconut source)

                    return nothing  #57 (line in Coconut source)

            if not _coconut_match_check_2:  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Branch):  #58 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Branch, 'Branch', 3)  #58 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #58 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #58 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_11[1]  #58 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_11[2]  #58 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #58 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_match_temp_12[0]  #58 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_12[1]  #58 (line in Coconut source)
                                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                    _coconut_match_check_2 = True  #58 (line in Coconut source)
                if _coconut_match_check_2:  #58 (line in Coconut source)
                    key = _coconut_match_set_name_key  #58 (line in Coconut source)
                    k = _coconut_match_set_name_k  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)
                    l = _coconut_match_set_name_l  #58 (line in Coconut source)
                    r = _coconut_match_set_name_r  #58 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #58 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, Branch((k, x), l, r))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)

                    if key < k:  #59 (line in Coconut source)
                        try:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = lookup is _coconut_recursive_func_0  #59 (line in Coconut source)
                        except _coconut.NameError:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = False  #59 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (key, l,), {}  #58 (line in Coconut source)
                            continue  #58 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            return _coconut_tail_call_of(lookup)(key, l)  #59 (line in Coconut source)
                    if k < key:  #59 (line in Coconut source)
                        try:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = lookup is _coconut_recursive_func_0  #59 (line in Coconut source)
                        except _coconut.NameError:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = False  #59 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (key, r,), {}  #58 (line in Coconut source)
                            continue  #58 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            return _coconut_tail_call_of(lookup)(key, r)  #59 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(x)  #59 (line in Coconut source)



            if _coconut_match_check_2 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def \\lookup', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
            return None  #51 (line in Coconut source)

    _coconut_recursive_func_0 = lookup  #51 (line in Coconut source)



@_coconut_tco  #63 (line in Coconut source)
def isWeightBalanced(t: Tree[T.Any]) -> bool:  #63 (line in Coconut source)
    """
    isWeightBalanced :: Tree a -> Bool
    -- whether the weights of the two sides never differ by more than a factor
    --  of 3
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(lambda l, r: 3 * weight(l) >= weight(r) and 3 * weight(r) >= weight(l), t)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWeightBalanced)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def isHeightBalanced(t: Tree[T.Any]) -> bool:  #72 (line in Coconut source)
    """
    isHeightBalanced :: Tree a -> Bool
    -- whether the heights of the two sides never differ by more than one
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(lambda l, r: abs(height(l) - height(r)) <= 1, t)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHeightBalanced)  #72 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _balanced(pred: _coconut.typing.Callable[[Tree[T.Any], Tree[T.Any]], bool], t: Tree[T.Any]) -> bool:  #80 (line in Coconut source)
        """Whether each branch's sides are as balanced as pred says."""  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Branch):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(t)  #80 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #83 (line in Coconut source)
            return True  #83 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #84 (line in Coconut source)
            l = t.left  #84 (line in Coconut source)
            r = t.right  #84 (line in Coconut source)
            return pred(l, r) and _balanced(pred, l) and _balanced(  #84 (line in Coconut source)
                pred, r)  #85 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('2 pred, t', {"pred": '_coconut.typing.Callable[[Tree[T.Any], Tree[T.Any]], bool]', "t": 'Tree[T.Any]', "return": 'bool'})  #80 (line in Coconut source)
    def _balanced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """Whether each branch's sides are as balanced as pred says."""  #80 (line in Coconut source)
        while True:  #80 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #80 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
            if not _coconut_match_check_3:  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Leaf):  #83 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, Leaf, 'Leaf', 0)  #83 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_3 = True  #83 (line in Coconut source)
                if _coconut_match_check_3:  #83 (line in Coconut source)

                    return True  #83 (line in Coconut source)

            if not _coconut_match_check_3:  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Branch):  #84 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, Branch, 'Branch', 3)  #84 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_16[1]  #84 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_16[2]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_3 = True  #84 (line in Coconut source)
                if _coconut_match_check_3:  #84 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #84 (line in Coconut source)
                    l = _coconut_match_set_name_l  #84 (line in Coconut source)
                    r = _coconut_match_set_name_r  #84 (line in Coconut source)

                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        return pred(l, r) and _balanced(pred, l) and _balanced(  #84 (line in Coconut source)
                            pred, r)  #85 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_tail_operand_0 = pred(l, r)  #84 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #84 (line in Coconut source)
                            return _coconut_tail_operand_0  #84 (line in Coconut source)
                        _coconut_tail_operand_0 = _balanced(pred, l)  #84 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #84 (line in Coconut source)
                            return _coconut_tail_operand_0  #84 (line in Coconut source)
                        try:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = _balanced is _coconut_recursive_func_1  #84 (line in Coconut source)
                        except _coconut.NameError:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = False  #84 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (pred, r,), {}  #84 (line in Coconut source)
                            continue  #84 (line in Coconut source)
                        else:  #84 (line in Coconut source)
                            return _coconut_tail_call_of(_balanced)(  #84 (line in Coconut source)
                                pred, r)  #85 (line in Coconut source)




            if _coconut_match_check_3 is False:  #80 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _balanced', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
            return None  #80 (line in Coconut source)

    _coconut_recursive_func_1 = _balanced  #80 (line in Coconut source)



@_coconut_tco  #89 (line in Coconut source)
def render(t: Tree[str]) -> str:  #89 (line in Coconut source)
    """
    render :: Tree String -> String
    -- a picture, for debugging
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_drawTree)(_rose(t))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #89 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _rose(t: Tree[str]) -> _Rose[str]:  #97 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Branch):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(t)  #97 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #99 (line in Coconut source)
            return _Node("*", [])  #99 (line in Coconut source)
        if _coconut.isinstance(t, Branch):  #100 (line in Coconut source)
            x = t.value  #100 (line in Coconut source)
            l = t.left  #100 (line in Coconut source)
            r = t.right  #100 (line in Coconut source)
            return _Node(x, [_rose(l), _rose(r)])  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Tree[str]', "return": '_Rose[str]'})  #97 (line in Coconut source)
    def _rose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_4:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Leaf):  #99 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, Leaf, 'Leaf', 0)  #99 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_4 = True  #99 (line in Coconut source)
            if _coconut_match_check_4:  #99 (line in Coconut source)

                return _coconut_tail_call_of(_Node)("*", [])  #99 (line in Coconut source)

        if not _coconut_match_check_4:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Branch):  #100 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Branch, 'Branch', 3)  #100 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_20[1]  #100 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_20[2]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_4 = True  #100 (line in Coconut source)
            if _coconut_match_check_4:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                l = _coconut_match_set_name_l  #100 (line in Coconut source)
                r = _coconut_match_set_name_r  #100 (line in Coconut source)

                return _coconut_tail_call_of(_Node)(x, [_rose(l), _rose(r)])  #100 (line in Coconut source)



        if _coconut_match_check_4 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rose', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




__all__ = [  #103 (line in Coconut source)
    "Tree",  #104 (line in Coconut source)
    "Leaf",  #105 (line in Coconut source)
    "Branch",  #106 (line in Coconut source)
    "size",  #107 (line in Coconut source)
    "weight",  #108 (line in Coconut source)
    "height",  #109 (line in Coconut source)
    "lookup",  #110 (line in Coconut source)
    "isWeightBalanced",  #111 (line in Coconut source)
    "isHeightBalanced",  #112 (line in Coconut source)
    "render"]  #113 (line in Coconut source)
