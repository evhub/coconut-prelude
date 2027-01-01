#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a8493a9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Functor/Foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Foldable: recursion schemes (the recursion-schemes package).

A recursive type is the fixed point of a base functor: project unrolls one
layer of a value (Python lists project to ListF, non-negative ints to
Maybe, Data.Tree's Node to TreeF, and Fix(layer) to its layer), and embed
rolls one back up. The schemes fold (cata, para, histo), unfold (ana, apo),
or both (hylo) one layer at a time:

    union ExprF:
        data Lit(n)
        data Add(a, b)
        data Mul(a, b)
        with:
            case def __fmap__:
                case(Add(a, b), f) = Add(f(a), f(b))
                case(Mul(a, b), f) = Mul(f(a), f(b))
                case(Lit(n), _) = Lit(n)

    case def evalAlg:
        case(Add(a, b)) = a + b
        case(Mul(a, b)) = a * b
        case(Lit(n)) = n

    cata(evalAlg, Fix(Add(Fix(Lit(2)), Fix(Mul(Fix(Lit(3)), Fix(Lit(4))))))) == 14

Every scheme runs in constant stack space, whatever the depth: one pass
unrolls the structure into a flat table of layers whose children are
indices (with fmap), and a second pass folds the table from the leaves up.
A base functor's __fmap__ must call its function once on each child.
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.instances import defines  #35 (line in Coconut source)
from prelude.base.instances import method  #35 (line in Coconut source)
from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #36 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import either  #37 (line in Coconut source)
from prelude.Control.Comonad import extract  #38 (line in Coconut source)
from prelude.Control.Comonad import duplicate  #38 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #39 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unfold as _unfold_cofree  #39 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #40 (line in Coconut source)
from prelude.Control.Monad.Free import Pure  #41 (line in Coconut source)
from prelude.Control.Monad.Free import resume  #41 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #42 (line in Coconut source)
from prelude.Data.Tree import Node  #43 (line in Coconut source)


class Fix(_coconut.collections.namedtuple("Fix", ('unFix',))):  #46 (line in Coconut source)
    """
    newtype Fix f = Fix {unFix :: f (Fix f)}
    """  #49 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('unFix',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFix,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

unFix = ((lambda _coconut_obj: _coconut_obj.unFix) if TYPE_CHECKING else _coconut.operator.attrgetter("unFix"))  #52 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ListF: 'ListF[_coconut.typing.Any]'  #55 (line in Coconut source)
class _coconut_union_ListF(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
    """
    data ListF a b = Nil | Cons a b
    -- the base functor of lists: fmap maps over the tail
    """  #59 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ListF[_coconut.typing.Any]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListF[_coconut.typing.Any]]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('Nil', 'Cons')  #55 (line in Coconut source)

    if TYPE_CHECKING:  #64 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Nil[_coconut_typevar_A_0], Cons[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ListF:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #64 (line in Coconut source)
                if _coconut.isinstance(self, Cons) or _coconut.isinstance(self, Nil):  #64 (line in Coconut source)
                    pass  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #64 (line in Coconut source)
            if _coconut.isinstance(self, Cons):  #66 (line in Coconut source)
                h = self.head  #66 (line in Coconut source)
                t = self.tail  #66 (line in Coconut source)
                return Cons(h, func(t))  #66 (line in Coconut source)
            if _coconut.isinstance(self, Nil):  #67 (line in Coconut source)
                return Nil()  #67 (line in Coconut source)


            raise _coconut.NotImplementedError  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ListF'}, classdict=_coconut.locals())  #64 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #64 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #64 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Cons):  #66 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Cons and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Cons, 'Cons', 2)  #66 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #66 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_temp_2[0]  #66 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_2[1]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    h = _coconut_match_set_name_h  #66 (line in Coconut source)
                    t = _coconut_match_set_name_t  #66 (line in Coconut source)
                    func = _coconut_match_set_name_func  #66 (line in Coconut source)

                    return Cons(h, func(t))  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 2:  #67 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Nil):  #67 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Nil and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Nil, 'Nil', 0)  #67 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)

                    return Nil()  #67 (line in Coconut source)



            if _coconut_match_check_0 is False:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ListF = _coconut.class_named(_coconut_py_str('ListF'))(_coconut_union_ListF)  #55 (line in Coconut source)
class Nil(_coconut_union_ListF[_coconut_typevar_A_0], _coconut.collections.namedtuple("Nil", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields_Cons(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #61 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: 'T.Any'):  #61 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def tail(self) -> 'T.Any':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_Cons(_coconut.NamedTuple("Cons", [("head", '_coconut_typevar_A_0'), ("tail", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class Cons(_coconut_union_ListF[_coconut_typevar_A_0], _coconut_data_fields_Cons[_coconut_typevar_A_0], _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        head: _coconut_typevar_A_0  #61 (line in Coconut source)
        tail: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #61 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    ListF: _coconut.typing.TypeAlias = _coconut.typing.Union[Nil[_coconut_typevar_A_0], Cons[_coconut_typevar_A_0]]  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_ListF.__union_variants__ = (Nil, Cons)  #55 (line in Coconut source)
    _coconut_union_ListF.__union__ = _coconut_union_ListF  #55 (line in Coconut source)
    ListF = _coconut_union_ListF  #55 (line in Coconut source)

class NodeF(_coconut.NamedTuple("NodeF", [("rootLabel", '_coconut.typing.Any'), ("subForest", '_coconut.typing.Sequence[T.Any]')])):  #70 (line in Coconut source)
    """
    data TreeF a b = NodeF {rootLabel :: a, subForest :: [b]}
    -- the base functor of Data.Tree's rose trees
    """  #74 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        rootLabel: _coconut.typing.Any  #70 (line in Coconut source)
        subForest: _coconut.typing.Sequence[T.Any]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> NodeF:  #76 (line in Coconut source)
        return NodeF(self.rootLabel, tuple((func(t) for t in self.subForest)))  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rootLabel', 'subForest'))  #77 (line in Coconut source)

TreeF = NodeF  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _is_sequence(t: T.Any) -> bool:  #83 (line in Coconut source)
    """Whether t is a Haskell list: a list, str, or plain tuple (not a data type)."""  #84 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        return (_coconut.isinstance)(t, (list, str)) or _is_plain_tuple(t)  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_tail_operand_0 = (_coconut.isinstance)(t, (list, str))  #85 (line in Coconut source)
        if _coconut_tail_operand_0:  #85 (line in Coconut source)
            return _coconut_tail_operand_0  #85 (line in Coconut source)
        return _coconut_tail_call_of(_is_plain_tuple)(t)  #85 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_sequence)  #83 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def project(t: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    project :: Recursive t => t -> Base t t
    -- unrolls one layer: Fix(layer) to layer, a list (or str or tuple) to
    --  ListF, an int n >= 0 to Maybe (Nothing for 0, Just(n - 1) otherwise),
    --  a Data.Tree Node to NodeF, or anything with a __project__ method
    """  #94 (line in Coconut source)
    _coconut_case_match_to_0 = t  #95 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #96 (line in Coconut source)
        _coconut_match_set_name_layer = _coconut.unmatched  #96 (line in Coconut source)
        layer = _coconut.unmatched  #96 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Fix):  #96 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Fix and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Fix, 'Fix', 1)  #96 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #96 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_match_temp_5[0]  #96 (line in Coconut source)
            _coconut_case_match_check_0 = True  #96 (line in Coconut source)
    if _coconut_case_match_check_0:  #96 (line in Coconut source)
        layer = _coconut_match_set_name_layer  #96 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
        return layer  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
            assert not _coconut.isinstance(t, Fix)  #98 (line in Coconut source)
        _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((defines)(t, "__project__")):  #98 (line in Coconut source)
            _coconut_case_match_check_0 = False  #98 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                assert (defines)(t, "__project__")  #98 (line in Coconut source)
            return _coconut_tail_call_of(method(t, "__project__"))()  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
        _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_is_sequence(t)):  #100 (line in Coconut source)
            _coconut_case_match_check_0 = False  #100 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                assert _is_sequence(t)  #100 (line in Coconut source)
            return Cons(t[0], t[1:]) if t else Nil()  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_0, int, 'int', 0) is not None)):  #102 (line in Coconut source)
            _coconut_case_match_check_0 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_coconut.bool() if TYPE_CHECKING else (t >= 0)):  #102 (line in Coconut source)
            _coconut_case_match_check_0 = False  #102 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                assert _coconut.isinstance(t, int)  #102 (line in Coconut source)
                assert t >= 0  #102 (line in Coconut source)
            if t:  #103 (line in Coconut source)
                return _coconut_tail_call_of(Just)(t - 1)  #103 (line in Coconut source)
            return nothing  #103 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
            _coconut_match_set_name_label = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_match_set_name_children = _coconut.unmatched  #104 (line in Coconut source)
            label = _coconut.unmatched  #104 (line in Coconut source)
            children = _coconut.unmatched  #104 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)):  #104 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #104 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_6[0]  #104 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_6[1]  #104 (line in Coconut source)
                _coconut_case_match_check_0 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_0:  #104 (line in Coconut source)
            label = _coconut_match_set_name_label  #104 (line in Coconut source)
            children = _coconut_match_set_name_children  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
            return NodeF(label, tuple(children))  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            assert not _coconut.isinstance(t, _coconut.unhandled_data_type(Node, 2)[0] or Node)  #106 (line in Coconut source)
        raise TypeError("no base functor for " + repr(t))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(project)  #88 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def embed(layer: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    embed :: Corecursive t => Base t t -> t
    -- rolls one layer back up: ListF to a list, Maybe to an int, NodeF to
    --  a Data.Tree Node, anything with an __embed__ method by that method,
    --  and any other layer to Fix(layer)
    """  #116 (line in Coconut source)
    _coconut_case_match_to_1 = layer  #117 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #118 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nil):  #118 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Nil and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Nil, 'Nil', 0)  #118 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
            _coconut_case_match_check_1 = True  #118 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #118 (line in Coconut source)
        return []  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            _coconut_match_set_name_h = _coconut.unmatched  #120 (line in Coconut source)
            _coconut_match_set_name_t = _coconut.unmatched  #120 (line in Coconut source)
            h = _coconut.unmatched  #120 (line in Coconut source)
            t = _coconut.unmatched  #120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Cons):  #120 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Cons and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Cons, 'Cons', 2)  #120 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #120 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_8[0]  #120 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_8[1]  #120 (line in Coconut source)
                _coconut_case_match_check_1 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_1:  #120 (line in Coconut source)
            h = _coconut_match_set_name_h  #120 (line in Coconut source)
            t = _coconut_match_set_name_t  #120 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
            return [h,] + list(t)  #121 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #122 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #122 (line in Coconut source)
            n = _coconut.unmatched  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #122 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #122 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_9[0]  #122 (line in Coconut source)
                _coconut_case_match_check_1 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_1:  #122 (line in Coconut source)
            n = _coconut_match_set_name_n  #122 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #122 (line in Coconut source)
            return n + 1  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #124 (line in Coconut source)
            assert not _coconut.isinstance(layer, (Nil, Cons, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #124 (line in Coconut source)
        _coconut_case_match_check_1 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_1 and not (layer == nothing):  #124 (line in Coconut source)
            _coconut_case_match_check_1 = False  #124 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                assert layer == nothing  #124 (line in Coconut source)
            return 0  #125 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #126 (line in Coconut source)
            _coconut_match_set_name_label = _coconut.unmatched  #126 (line in Coconut source)
            _coconut_match_set_name_children = _coconut.unmatched  #126 (line in Coconut source)
            label = _coconut.unmatched  #126 (line in Coconut source)
            children = _coconut.unmatched  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, NodeF):  #126 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NodeF and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, NodeF, 'NodeF', 2)  #126 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_10[0]  #126 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_10[1]  #126 (line in Coconut source)
                _coconut_case_match_check_1 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_1:  #126 (line in Coconut source)
            label = _coconut_match_set_name_label  #126 (line in Coconut source)
            children = _coconut_match_set_name_children  #126 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #126 (line in Coconut source)
            return _coconut_tail_call_of(Node)(label, list(children))  #127 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #128 (line in Coconut source)
            assert not _coconut.isinstance(layer, NodeF)  #128 (line in Coconut source)
        _coconut_case_match_check_1 = True  #128 (line in Coconut source)
        if _coconut_case_match_check_1 and not ((defines)(layer, "__embed__")):  #128 (line in Coconut source)
            _coconut_case_match_check_1 = False  #128 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                assert (defines)(layer, "__embed__")  #128 (line in Coconut source)
            return _coconut_tail_call_of(method(layer, "__embed__"))()  #129 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nil) or _coconut.isinstance(_coconut_case_match_to_1, Cons) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, NodeF):  #117 (line in Coconut source)
                _coconut.match_already_handled()  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #117 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #117 (line in Coconut source)

    return Fix(layer)  #130 (line in Coconut source)


# The engine: unroll into a table, then fold it from the leaves up.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #110 (line in Coconut source)


class _Hole(_coconut.NamedTuple("_Hole", [("index", 'int')])):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('index',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        index: int  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #136 (line in Coconut source)


class _Done(_coconut.collections.namedtuple("_Done", ('value',))):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('value',)  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> _Done:  #140 (line in Coconut source)
        return self  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #140 (line in Coconut source)

def _unroll(  #143 (line in Coconut source)
    coalg: _coconut.typing.Callable[[T.Any], T.Any],  #144 (line in Coconut source)
    seed: T.Any,  #145 (line in Coconut source)
    expand: _coconut.typing.Callable[[T.Any], bool]=const(True)) -> (  #146 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #147 (line in Coconut source)
    """
    Unroll seed with coalg into (seeds, layers), where layers[i] is
    coalg(seeds[i]) with each child replaced by the _Hole of its index (or
    left alone if expand(child) is False); children always come after
    their parents.
    """  #153 (line in Coconut source)
    seeds: T.List[T.Any] = [seed,]  #154 (line in Coconut source)

    def hole(child: T.Any) -> T.Any:  #156 (line in Coconut source)
        if not expand(child):  #157 (line in Coconut source)
            return child  #158 (line in Coconut source)
        seeds.append(child)  # NOQA (building the table)  #159 (line in Coconut source)
        return _Hole(len(seeds) - 1)  #160 (line in Coconut source)

    # seeds grows as this runs, so it visits every seed
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hole, None, lambda: {"T": lambda: T})  #156 (line in Coconut source)


    layers = [fmap(hole, coalg(s)) for s in seeds]  #163 (line in Coconut source)
    return (seeds, layers)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #143 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _fill(value: _coconut.typing.Callable[[int], T.Any], layer: T.Any) -> T.Any:  #167 (line in Coconut source)
    """Replace each _Hole child of layer with value(index), and unwrap finished (_Done) children."""  #168 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #169 (line in Coconut source)
        lambda child: value(  #170 (line in Coconut source)
            child.index  #171 (line in Coconut source)
        ) if (_coconut.isinstance)(child, _Hole) else child.value if (_coconut.isinstance)(child, _Done) else child,  #172 (line in Coconut source)
        layer)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #167 (line in Coconut source)


def _fold_table(  #177 (line in Coconut source)
    layers: T.List[T.Any],  #178 (line in Coconut source)
    combine: _coconut.typing.Callable[[int, T.Any, _coconut.typing.Callable[[int], T.Any]], T.Any]  #179 (line in Coconut source)
    ) -> T.Any:  #180 (line in Coconut source)
    results: T.List[T.Any] = [None,] * len(layers)  #181 (line in Coconut source)

    def fill(i: int) -> None:  #183 (line in Coconut source)
        results[i] = combine(i, layers[i], results.__getitem__)  # NOQA (filling in the table)  #184 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"int": lambda: int})  #183 (line in Coconut source)


    (  #186 (line in Coconut source)
        (consume)(  #189 (line in Coconut source)
        (map)(fill,  #188 (line in Coconut source)
        reversed(range(len(layers))))))  #187 (line in Coconut source)
    return results[0]  #191 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_table)  #177 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def hylo(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    hylo :: Functor f => (f b -> b) -> (a -> f a) -> a -> b
    -- unfolds seed with coalg and folds the result with alg, without
    --  building the intermediate structure
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_fold_table)(_unroll(coalg, seed)[1], lambda i, layer, result: alg(_fill(result, layer)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hylo)  #197 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def cata(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #206 (line in Coconut source)
    """
    cata :: Recursive t => (Base t a -> a) -> t -> a
    -- folds t bottom-up: alg gets each layer with its children already folded
    """  #210 (line in Coconut source)
    if _is_sequence(t):  #213 (line in Coconut source)
        return reduce(lambda acc, x: alg(Cons(x, acc)), reversed(t), alg(Nil()))  #212 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, project, t)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cata)  #206 (line in Coconut source)


fold = cata  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def para(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #221 (line in Coconut source)
    """
    para :: Recursive t => (Base t (t, a) -> a) -> t -> a
    -- like cata, but alg also sees each original child: its children are
    --  (subtree, folded result) pairs
    """  #226 (line in Coconut source)
    _coconut_where_seeds_0, _coconut_where_layers_0 = _unroll(project, t)  #230 (line in Coconut source)


    return _coconut_tail_call_of(_fold_table)(  #227 (line in Coconut source)
        _coconut_where_layers_0, lambda i, layer, result: alg(_fill(lambda j: (_coconut_where_seeds_0[j], result(j)), layer)))  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #221 (line in Coconut source)


def histo(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #233 (line in Coconut source)
    """
    histo :: Recursive t => (Base t (Cofree (Base t) a) -> a) -> t -> a
    -- like cata, but alg sees the whole history of results below each
    --  layer, as Cofree values (head is a child's result, tail its layer)
    """  #238 (line in Coconut source)
    return _fold_table(  #239 (line in Coconut source)
        _unroll(project, t)[1],  #240 (line in Coconut source)
        lambda i, layer, result: _histo_step(alg, _fill(result, layer))  #241 (line in Coconut source)
        ).head  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histo)  #233 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _histo_step(alg: _coconut.typing.Callable[[T.Any], T.Any], filled: T.Any) -> Cofree:  #245 (line in Coconut source)
    return _coconut_tail_call_of(Cofree)(alg(filled), filled)  #246 (line in Coconut source)


# Unfolds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_histo_step)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def ana(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    ana :: Corecursive t => (a -> Base t a) -> a -> t
    -- unfolds seed top-down, building the structure with embed (ListF
    --  layers build a list, Maybe layers an int, other layers Fix values)
    """  #257 (line in Coconut source)
    _coconut_where_layers_1 = _unroll(coalg, seed)[1]  #263 (line in Coconut source)


    if all(((_coconut.isinstance)(layer, (Nil, Cons)) for layer in _coconut_where_layers_1)):  #260 (line in Coconut source)
        return _coconut_tail_call_of(_ana_list)(_coconut_where_layers_1)  #259 (line in Coconut source)
    return _coconut_tail_call_of(_fold_table)(_coconut_where_layers_1, lambda i, layer, result: embed(_fill(result, layer)))  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ana)  #252 (line in Coconut source)


def _ana_list(layers: T.List[T.Any]) -> T.List[T.Any]:  #266 (line in Coconut source)
    return [layer.head for layer in layers if (_coconut.isinstance)(layer, Cons)]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ana_list)  #266 (line in Coconut source)


unfold_ = ana  #270 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def apo(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #273 (line in Coconut source)
    """
    apo :: Corecursive t => (a -> Base t (Either t a)) -> a -> t
    -- like ana, but coalg can end a branch early with Left(finished subtree)
    --  (and continue it with Right(seed))
    """  #278 (line in Coconut source)
    _coconut_where_layers_2 = _unroll(  #280 (line in Coconut source)
        _coconut_base_compose(coalg, (_coconut_partial(fmap, _unwrap_apo), 0, False)), seed, lambda child: not ((_coconut.isinstance)(child, _Done))  #281 (line in Coconut source)
        )[1]  #282 (line in Coconut source)


    return _coconut_tail_call_of(_fold_table)(_coconut_where_layers_2, lambda i, layer, result: embed(_fill(result, layer)))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(apo)  #273 (line in Coconut source)


def _unwrap_apo(e: T.Any) -> T.Any:  #285 (line in Coconut source)
    return e.x if (isinstance)(e, Right) else _Done(e.x)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwrap_apo)  #285 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def refix(t: T.Any) -> T.Any:  #289 (line in Coconut source)
    """
    refix :: (Recursive s, Corecursive t, Base s ~ Base t) => s -> t
    -- converts between fixed points of the same base functor, e.g. a list
    --  to a Fix of ListF layers
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(cata)(Fix, t)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refix)  #289 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #298 (line in Coconut source)
    """
    hoist :: (Recursive s, Corecursive t) => (forall a. Base s a -> Base t a) -> s -> t
    -- applies nat to every layer
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(cata)(_coconut_base_compose(nat, (embed, 0, False)), t)  #303 (line in Coconut source)


# More schemes:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #298 (line in Coconut source)


refold = hylo  #308 (line in Coconut source)


def zygo(helper: _coconut.typing.Callable[[T.Any], T.Any], alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #311 (line in Coconut source)
    """
    zygo :: Recursive t => (Base t b -> b) -> (Base t (b, a) -> a) -> t -> a
    -- folds with alg, which also sees the results of a second fold: its
    --  children are (helper's result, alg's result) pairs
    """  #316 (line in Coconut source)
    return hylo(lambda layer: (helper(fmap(_coconut.operator.itemgetter((0)), layer)), alg(layer)), project, t)[1]  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zygo)  #311 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _futu_layer(coalg: _coconut.typing.Callable[[T.Any], T.Any], program: T.Any) -> T.Any:  #320 (line in Coconut source)
    """A coalgebra for programs of layers, which unfolds their results with coalg."""  #321 (line in Coconut source)
    return _coconut_tail_call_of((either))(ident, coalg, resume(program))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_futu_layer)  #320 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def futu(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #325 (line in Coconut source)
    """
    futu :: Corecursive t => (a -> Base t (Free (Base t) a)) -> a -> t
    -- like ana, but coalg can give any number of layers at once: its
    --  children are programs from Control.Monad.Free (Pure(seed), or
    --  Free(layer) or liftF(layer) for a layer)
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(ana)(_coconut_partial(_futu_layer, coalg), Pure(seed))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(futu)  #325 (line in Coconut source)


def chrono(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #335 (line in Coconut source)
    """
    chrono :: Functor f => (f (Cofree f b) -> b) -> (a -> f (Free f a)) -> a -> b
    -- unfolds seed like futu, and folds the result like histo
    """  #339 (line in Coconut source)
    return hylo(_coconut_partial(_histo_step, alg), _coconut_partial(_futu_layer, coalg), Pure(seed)).head  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chrono)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def elgot(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #343 (line in Coconut source)
    """
    elgot :: Functor f => (f a -> a) -> (b -> Either a (f b)) -> b -> a
    -- like hylo, but coalg can end a branch early with Left(its result)
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_fold_table)(  #348 (line in Coconut source)
        _unroll(_coconut_base_compose(coalg, (_coconut_partial(either, _Done, ident), 0, False)), seed)[1],  #349 (line in Coconut source)
        lambda i, layer, result: layer.value if (_coconut.isinstance)(layer, _Done) else alg(  #350 (line in Coconut source)
            _fill(result, layer)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elgot)  #343 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def coelgot(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #356 (line in Coconut source)
    """
    coelgot :: Functor f => ((a, f b) -> b) -> (a -> f a) -> a -> b
    -- like hylo, but alg also sees the seed that each layer came from
    """  #360 (line in Coconut source)
    _coconut_where_seeds_1, _coconut_where_layers_3 = _unroll(coalg, seed)  #364 (line in Coconut source)


    return _coconut_tail_call_of(_fold_table)(  #361 (line in Coconut source)
        _coconut_where_layers_3, lambda i, layer, result: alg((_coconut_where_seeds_1[i], _fill(result, layer))))  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(coelgot)  #356 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def prepro(nat: _coconut.typing.Callable[[T.Any], T.Any], alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #367 (line in Coconut source)
    """
    prepro :: (Recursive t, Corecursive t) => (forall b. Base t b -> Base t b) -> (Base t a -> a) -> t -> a
    -- like cata, but applies nat to the layers below each layer first (so
    --  n times to a layer at depth n)
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, _coconut_base_compose(project, (_coconut_partial(fmap, _coconut_partial(hoist, nat)), 0, False)), t)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepro)  #367 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def postpro(nat: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #376 (line in Coconut source)
    """
    postpro :: (Corecursive t, Recursive t) => (forall b. Base t b -> Base t b) -> (a -> Base t a) -> a -> t
    -- like ana, but applies nat to everything below each layer that's made
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(_coconut_base_compose(_coconut_partial(fmap, _coconut_partial(hoist, nat)), (embed, 0, False)), coalg, seed)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postpro)  #376 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def transverse(func: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #384 (line in Coconut source)
    """
    transverse :: (Recursive s, Corecursive t, Functor f) => (forall a. Base s (f a) -> f (Base t a)) -> s -> f t
    -- an effectful hoist
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(cata)(_coconut_base_compose(func, (_coconut_partial(fmap, embed), 0, False)), t)  #389 (line in Coconut source)


# Mendler-style folds, whose algebras get the recursive calls to make (so
#  they recurse as deep as the structure, unlike the other schemes):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transverse)  #384 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def mcata(alg: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], t: T.Any) -> T.Any:  #396 (line in Coconut source)
    """
    mcata :: (forall y. (y -> c) -> f y -> c) -> Fix f -> c
    -- alg gets a function that folds a child, and the layer
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(alg)(_coconut_partial(mcata, alg), project(t))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mcata)  #396 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def mpara(alg: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], t: T.Any) -> T.Any:  #404 (line in Coconut source)
    """
    mpara :: (forall y. (y -> c) -> (y -> Fix f) -> f y -> c) -> Fix f -> c
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(alg)(_coconut_partial(mpara, alg), ident, project(t))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mpara)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def mhisto(alg: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], t: T.Any) -> T.Any:  #411 (line in Coconut source)
    """
    mhisto :: (forall y. (y -> c) -> (y -> f y) -> f y -> c) -> Fix f -> c
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(alg)(_coconut_partial(mhisto, alg), project, project(t))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhisto)  #411 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def mzygo(  #418 (line in Coconut source)
    helper: _coconut.typing.Callable[[T.Any], T.Any],  #419 (line in Coconut source)
    alg: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any],  #420 (line in Coconut source)
    t: T.Any  #421 (line in Coconut source)
    ) -> T.Any:  #422 (line in Coconut source)
    """
    mzygo :: (forall y. f b -> b) -> (forall y. (y -> c) -> (y -> b) -> f y -> c) -> Fix f -> c
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(alg)(_coconut_partial(mzygo, helper, alg), _coconut_partial(cata, helper), project(t))  #426 (line in Coconut source)


# Generalized folds, which any comonad gives one of:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzygo)  #418 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def gcata(dist: _coconut.typing.Callable[[T.Any], T.Any], alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #432 (line in Coconut source)
    """
    gcata :: (Recursive t, Comonad w) => (forall b. Base t (w b) -> w (Base t b)) -> (Base t (w a) -> a) -> t -> a
    -- cata with a comonad (from its distributive law, dist) around each
    --  child: distCata, distPara, distZygo(helper), and distHisto give
    --  cata, para, zygo, and histo
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of((alg))(extract(cata(_coconut_base_compose(_coconut_lambda_partial(fmap, lambda w: duplicate(fmap(alg, w))), (dist, 0, False)), t)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcata)  #432 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def distCata(layer: T.Any) -> Identity[T.Any]:  #442 (line in Coconut source)
    """
    distCata :: Functor f => f (Identity a) -> Identity (f a)
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(Identity)(fmap(extract, layer))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distCata)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def distZygo(helper: _coconut.typing.Callable[[T.Any], T.Any], layer: T.Any) -> Env[T.Any, T.Any]:  #449 (line in Coconut source)
    """
    distZygo :: Functor f => (f b -> b) -> f (Env b a) -> Env b (f a)
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(Env)(helper(fmap(((lambda _coconut_obj: _coconut_obj.environment) if TYPE_CHECKING else _coconut.operator.attrgetter("environment")), layer)), fmap(extract, layer))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distZygo)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def distPara(layer: T.Any) -> Env[T.Any, T.Any]:  #456 (line in Coconut source)
    """
    distPara :: Corecursive t => Base t (Env t a) -> Env t (Base t a)
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(distZygo)(embed, layer)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distPara)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def distHisto(layer: T.Any) -> Cofree[T.Any]:  #463 (line in Coconut source)
    """
    distHisto :: Functor f => f (Cofree f a) -> Cofree f (f a)
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_cofree)(lambda ws: (fmap(extract, ws), fmap(((lambda _coconut_obj: _coconut_obj.tail) if TYPE_CHECKING else _coconut.operator.attrgetter("tail")), ws)), layer)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distHisto)  #463 (line in Coconut source)


__all__ = [  #470 (line in Coconut source)
    "Fix",  #471 (line in Coconut source)
    "unFix",  #472 (line in Coconut source)
    "ListF",  #473 (line in Coconut source)
    "Nil",  #474 (line in Coconut source)
    "Cons",  #475 (line in Coconut source)
    "NodeF",  #476 (line in Coconut source)
    "TreeF",  #477 (line in Coconut source)
    "project",  #478 (line in Coconut source)
    "embed",  #479 (line in Coconut source)
    "hylo",  #480 (line in Coconut source)
    "cata",  #481 (line in Coconut source)
    "fold",  #482 (line in Coconut source)
    "para",  #483 (line in Coconut source)
    "Cofree",  #484 (line in Coconut source)
    "histo",  #485 (line in Coconut source)
    "ana",  #486 (line in Coconut source)
    "unfold_",  #487 (line in Coconut source)
    "apo",  #488 (line in Coconut source)
    "refix",  #489 (line in Coconut source)
    "hoist",  #490 (line in Coconut source)
    "refold",  #491 (line in Coconut source)
    "zygo",  #492 (line in Coconut source)
    "futu",  #493 (line in Coconut source)
    "chrono",  #494 (line in Coconut source)
    "mcata",  #495 (line in Coconut source)
    "mpara",  #496 (line in Coconut source)
    "mhisto",  #497 (line in Coconut source)
    "mzygo",  #498 (line in Coconut source)
    "elgot",  #499 (line in Coconut source)
    "coelgot",  #500 (line in Coconut source)
    "prepro",  #501 (line in Coconut source)
    "postpro",  #502 (line in Coconut source)
    "transverse",  #503 (line in Coconut source)
    "gcata",  #504 (line in Coconut source)
    "distCata",  #505 (line in Coconut source)
    "distPara",  #506 (line in Coconut source)
    "distZygo",  #507 (line in Coconut source)
    "distHisto"]  #508 (line in Coconut source)
