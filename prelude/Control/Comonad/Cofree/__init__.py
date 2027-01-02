#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x477e2bff

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Comonad/Cofree/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Cofree (the free package): the cofree comonad of a
functor f, a tree in which every node has a value (head) and an f of
subtrees (tail). With f = Maybe it's a non-empty list, with f = [] a rose
tree, and with f = Identity an infinite stream.

A Cofree is lazy: the tails that unfold, coiter, fmap, and extend make are
only computed when they're looked at, so it can be infinite.

    nats = coiter(n => Identity(n + 1), 0)
    unwrap(unwrap(nats).runIdentity).runIdentity.head == 2
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.instances import noInstance  #18 (line in Coconut source)
from prelude.base.show import showsPrec  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Comonad import extract  #21 (line in Coconut source)
from prelude.Control.Comonad import extend  #21 (line in Coconut source)
from prelude.Control.Comonad.Env import EnvT  #22 (line in Coconut source)
from prelude.Control.Comonad.Store import StoreT  #23 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #26 (line in Coconut source)
from prelude.Data.Tree import Node  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
class LazyTail(_coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    A value (head), and something that's only computed once it's looked at (tail).
    """  #33 (line in Coconut source)

    __match_args__ = ("head", "tail")  #35 (line in Coconut source)

    def __init__(self, head: _coconut_typevar_A_0, tail: T.Any) -> None:  #37 (line in Coconut source)
        self.head: _coconut_typevar_A_0 = head  #38 (line in Coconut source)
        self._tail = lambda: tail  #39 (line in Coconut source)


    @classmethod  #41 (line in Coconut source)
    def lazy(cls, head: T.Any, tail: _coconut.typing.Callable[[], T.Any]) -> T.Self:  #42 (line in Coconut source)
        """One whose tail is computed (once) when it's needed."""  #43 (line in Coconut source)
        w = cls(head, None)  #44 (line in Coconut source)
        w._tail = memoize(1)(tail)  # NOQA (setting up the lazy tail)  #45 (line in Coconut source)
        return w  #46 (line in Coconut source)


    @property  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def tail(self) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(self._tail)()  #49 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #51 (line in Coconut source)
        return ((isinstance)(other, type(self))  #52 (line in Coconut source)
            and self.head == other.head  #53 (line in Coconut source)
            and self.tail == other.tail)  #54 (line in Coconut source)


    def __hash__(self) -> int:  #57 (line in Coconut source)
        return hash((type(self), self.head, self.tail))  #57 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #59 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :< " + showsPrec(6, self.tail)(""))  #61 (line in Coconut source)

        return lambda s: (f"({_coconut_where_inner_0})" if d > 5 else _coconut_where_inner_0) + s  #60 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return f"{type(self).__name__}({self.head!r}, ...)"  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #78 (line in Coconut source)
class Cofree(LazyTail[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
    """
    data Cofree f a = a :< f (Cofree f a)
    -- Cofree(head, tail), or Cofree.lazy(head, () => tail). A Functor,
    --  Comonad, Foldable, and Traversable (if f is one)
    """  #71 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Cofree[_coconut_typevar_B_0]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(func(self.head), lambda: fmap(_coconut_partial(fmap, func), self.tail))  #74 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_1:  #76 (line in Coconut source)
        return self.head  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[Cofree[_coconut_typevar_A_1]], _coconut_typevar_B_1]) -> Cofree[_coconut_typevar_B_1]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(func(self), lambda: fmap(_coconut_partial(extend, func), self.tail))  #79 (line in Coconut source)


    def __unwrap__(self) -> T.Any:  #81 (line in Coconut source)
        return self.tail  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __lower__(self) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(extract, self.tail)  #83 (line in Coconut source)


    def __toList__(self) -> T.Iterator[_coconut_typevar_A_1]:  #85 (line in Coconut source)
        return iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #85 (line in Coconut source)
            (lambda: (self.head,), lambda: flatten((toList(w) for w in toList(self.tail)))))))  #86 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]) -> T.Any:  #89 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Cofree, func(self.head), traverse(_coconut_partial(traverse, func), self.tail))  #90 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #90 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #90 (line in Coconut source)

if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def unwrap(w: T.Any) -> T.Any:  #93 (line in Coconut source)
        """
    unwrap :: ComonadCofree f w => w a -> f (w a)
    -- the tail of a Cofree. A NonEmpty is a Cofree Maybe, a Tree is a Cofree
    --  [], and a transformer has what the comonad inside it does. For a type
    --  of your own, define an __unwrap__ method.
    """  #93 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EnvT, 'EnvT', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, StoreT, 'StoreT', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_w_0 = w  #101 (line in Coconut source)
        if (defines)(_coconut_case_w_0, "__unwrap__"):  #101 (line in Coconut source)
            return method(_coconut_case_w_0, "__unwrap__")()  #101 (line in Coconut source)
        if _coconut.isinstance(w, NonEmpty) and _coconut.bool():  #102 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(w))[1]  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #102 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #102 (line in Coconut source)
            return nothing  #102 (line in Coconut source)
        _coconut_case_item_1 = w  #103 (line in Coconut source)
        if _coconut.bool():  #103 (line in Coconut source)
            x = xs = _coconut_sentinel  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, NonEmpty)  #103 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(_coconut_case_item_1))[1]  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #103 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #103 (line in Coconut source)
            return Just(NonEmpty(x, xs))  #103 (line in Coconut source)
        if _coconut.isinstance(w, Node):  #104 (line in Coconut source)
            ws = _coconut_sentinel  #104 (line in Coconut source)
            return ws  #104 (line in Coconut source)
        if _coconut.isinstance(w, IdentityT):  #105 (line in Coconut source)
            _coconut_case_w_1 = _coconut_sentinel  #105 (line in Coconut source)
            return fmap(IdentityT, unwrap(_coconut_case_w_1))  #105 (line in Coconut source)
        if _coconut.isinstance(w, EnvT):  #106 (line in Coconut source)
            e = _coconut_case_w_2 = _coconut_sentinel  #106 (line in Coconut source)
            return fmap(_coconut_partial(EnvT, e), unwrap(_coconut_case_w_2))  #106 (line in Coconut source)
        if _coconut.isinstance(w, StoreT):  #107 (line in Coconut source)
            _coconut_case_w_3 = s = _coconut_sentinel  #107 (line in Coconut source)
            return fmap(_coconut_complex_partial(StoreT, {1: s}, 2, ()), unwrap(_coconut_case_w_3))  #107 (line in Coconut source)
        if _coconut.isinstance(w, TracedT):  #108 (line in Coconut source)
            _coconut_case_w_4 = _coconut_sentinel  #108 (line in Coconut source)
            return fmap(TracedT, unwrap(_coconut_case_w_4))  #108 (line in Coconut source)
        _coconut_case_w_5 = _coconut_sentinel  #109 (line in Coconut source)
        return noInstance("ComonadCofree", _coconut_case_w_5)  #109 (line in Coconut source)


else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #93 (line in Coconut source)
    def unwrap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    unwrap :: ComonadCofree f w => w a -> f (w a)
    -- the tail of a Cofree. A NonEmpty is a Cofree Maybe, a Tree is a Cofree
    --  [], and a transformer has what the comonad inside it does. For a type
    --  of your own, define an __unwrap__ method.
    """  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #101 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                w = _coconut_match_set_name_w  #101 (line in Coconut source)
                if (defines)(w, "__unwrap__"):  #101 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #101 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #101 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__unwrap__"))()  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_0 = False  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if not TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))) if _coconut_match_args_len == 1 else False  #102 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))):  #102 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #102 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0[1]  #102 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #102 (line in Coconut source)
                                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                    _coconut_match_check_0 = True  #102 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #102 (line in Coconut source)
                            _coconut_match_check_0 = None  #102 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, NonEmpty, 'NonEmpty', 2, ())  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #102 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #102 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(NonEmpty(_, []))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)

                    return nothing  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #103 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))):  #103 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NonEmpty, 'NonEmpty', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #103 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[1]  #103 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_6) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0)):  #103 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_6), _coconut_match_temp_6)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_6) is not _coconut.list else _coconut_match_temp_6  #103 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_7) >= 1:  #103 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #103 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut_match_temp_7[1:]  #103 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_8  #103 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #103 (line in Coconut source)
                            _coconut_match_check_0 = None  #103 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, NonEmpty, 'NonEmpty', 2, ())  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #103 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #103 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types))):  #103 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(NonEmpty(_, [x, *xs]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(NonEmpty(x, xs))  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)):  #104 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Node, 'Node', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_ws = _coconut_match_temp_10[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #104 (line in Coconut source)
                        _coconut_match_check_0 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Node, 'Node', 2, ())  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                ws = _coconut_match_set_name_ws  #104 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                    ws, = _coconut_match_iterators_0.finish((0,), ws)  #104 (line in Coconut source)

                return ws  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, IdentityT if TYPE_CHECKING or _coconut_type(IdentityT) is _coconut_type else _coconut_checkable(IdentityT)):  #105 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_12[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #105 (line in Coconut source)
                        _coconut_match_check_0 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, IdentityT, 'IdentityT', 1, ())  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                w = _coconut_match_set_name_w  #105 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #105 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #105 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(IdentityT, unwrap(w))  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EnvT if TYPE_CHECKING or _coconut_type(EnvT) is _coconut_type else _coconut_checkable(EnvT)):  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, EnvT, 'EnvT', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_14[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_14[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #106 (line in Coconut source)
                        _coconut_match_check_0 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, EnvT, 'EnvT', 2, ())  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                e = _coconut_match_set_name_e  #106 (line in Coconut source)
                w = _coconut_match_set_name_w  #106 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #106 (line in Coconut source)
                    w, = _coconut_match_iterators_0.finish((0,), w)  #106 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(EnvT, e), unwrap(w))  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, StoreT if TYPE_CHECKING or _coconut_type(StoreT) is _coconut_type else _coconut_checkable(StoreT)):  #107 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, StoreT, 'StoreT', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_16[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_16[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #107 (line in Coconut source)
                        _coconut_match_check_0 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, StoreT, 'StoreT', 2, ())  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                w = _coconut_match_set_name_w  #107 (line in Coconut source)
                s = _coconut_match_set_name_s  #107 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                    s, = _coconut_match_iterators_0.finish((0,), s)  #107 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_complex_partial(StoreT, {1: s}, 2, ()), unwrap(w))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TracedT if TYPE_CHECKING or _coconut_type(TracedT) is _coconut_type else _coconut_checkable(TracedT)):  #108 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_18[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, TracedT, 'TracedT', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                w = _coconut_match_set_name_w  #108 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #108 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TracedT, unwrap(w))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #109 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_19  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                w = _coconut_match_set_name_w  #109 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #109 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ComonadCofree", w)  #109 (line in Coconut source)



        if not _coconut_match_check_0:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unwrap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #93 (line in Coconut source)




@_coconut_tco  #112 (line in Coconut source)
def section(xs: T.Any) -> Cofree[T.Any]:  #112 (line in Coconut source)
    """
    section :: Comonad f => f a -> Cofree f a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(extract(xs), lambda: extend(section, xs))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #112 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def coiter(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut_typevar_A_2) -> Cofree[_coconut_typevar_A_2]:  #119 (line in Coconut source)
    """
    coiter :: Functor f => (a -> f a) -> a -> Cofree f a
    -- x, then everything that func leads to from it
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(x, lambda: fmap(_coconut_partial(coiter, func), func(x)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coiter)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def coiterW(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> Cofree[T.Any]:  #127 (line in Coconut source)
    """
    coiterW :: (Comonad w, Functor f) => (w a -> f (w a)) -> w a -> Cofree f a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(extract(w), lambda: fmap(_coconut_partial(coiterW, func), func(w)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coiterW)  #127 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_B_2], (_coconut.typing.Tuple[_coconut_typevar_A_3, T.Any])], seed: _coconut_typevar_B_2) -> Cofree[_coconut_typevar_A_3]:  #134 (line in Coconut source)
    """
    unfold :: Functor f => (b -> (a, f b)) -> b -> Cofree f a
    """  #137 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_seeds_0 = func(seed)  #139 (line in Coconut source)


    return _coconut_tail_call_of(Cofree.lazy)(_coconut_where_x_0, lambda: fmap(_coconut_partial(unfold, func), _coconut_where_seeds_0))  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    unfoldM :: (Traversable f, Monad m) => (b -> m (a, f b)) -> b -> m (Cofree f a)
    """  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #146 (line in Coconut source)
            _coconut_match_set_name_seeds = _coconut.unmatched  #146 (line in Coconut source)
            x = _coconut.unmatched  #147 (line in Coconut source)
            seeds = _coconut.unmatched  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seeds))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_args[0]  #146 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seeds))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #146 (line in Coconut source)
        _coconut_match_set_name_seeds = _coconut_match_temp_20[1]  #146 (line in Coconut source)
        if _coconut_match_kwargs:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, seeds))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
        x = _coconut_match_set_name_x  #146 (line in Coconut source)
        seeds = _coconut_match_set_name_seeds  #146 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #146 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, seeds))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(Cofree, x), traverse(_coconut_partial(unfoldM, func), seeds))  #147 (line in Coconut source)

    return _coconut_tail_call_of((bind))(func(seed), (_coconut_lambda_0))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #142 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def hoistCofree(nat: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[_coconut_typevar_A_4]) -> Cofree[_coconut_typevar_A_4]:  #151 (line in Coconut source)
    """
    hoistCofree :: Functor f => (forall x. f x -> g x) -> Cofree f a -> Cofree g a
    -- applies nat to every tail
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(w.head, lambda: nat(fmap(_coconut_partial(hoistCofree, nat), w.tail)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistCofree)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def leaves(func: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[T.Any]) -> T.Any:  #159 (line in Coconut source)
    """
    leaves :: (Applicative f, Traversable g) => (a -> f a) -> Cofree g a -> f (Cofree g a)
    -- a traversal of the values that have nothing below them
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_traverse_where)(func, (lambda children: not children), w)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaves)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def shoots(func: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[T.Any]) -> T.Any:  #167 (line in Coconut source)
    """
    shoots :: (Applicative f, Traversable g) => (a -> f a) -> Cofree g a -> f (Cofree g a)
    -- a traversal of the values that have something below them
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_traverse_where)(func, (lambda children: bool(children)), w)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shoots)  #167 (line in Coconut source)


def telescoped(path: _coconut.typing.Iterable[T.Any]) -> T.Any:  #175 (line in Coconut source)
    """
    telescoped :: [Lens' (g (Cofree g a)) (Cofree g a)] -> Lens' (Cofree g a) a
    -- the optic of one value below, given the way to it through each tail:
    --  view(telescoped([ix(0), ix(2)]), w)
    """  #180 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens as _coconut_where_lens_0  #182 (line in Coconut source)


    return _coconut_forward_compose(_coconut_where_lens_0(((lambda _coconut_obj: _coconut_obj.head) if TYPE_CHECKING else _coconut.operator.attrgetter("head")), lambda w, x: Cofree(x, w.tail)), telescoped_(path))  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(telescoped)  #175 (line in Coconut source)


def telescoped_(path: _coconut.typing.Iterable[T.Any]) -> T.Any:  #185 (line in Coconut source)
    """
    telescoped_ :: [Lens' (g (Cofree g a)) (Cofree g a)] -> Lens' (Cofree g a) (Cofree g a)
    -- the optic of everything there, rather than just its value
    """  #189 (line in Coconut source)
    from prelude.Control.Lens.Lens import lens as _coconut_where_lens_1  #191 (line in Coconut source)
    _coconut_where_tail_lens_0 = _coconut_where_lens_1(((lambda _coconut_obj: _coconut_obj.tail) if TYPE_CHECKING else _coconut.operator.attrgetter("tail")), lambda w, below: Cofree(w.head, below))  #192 (line in Coconut source)


    return reduce((lambda optic, step: _coconut_forward_compose(step, _coconut_where_tail_lens_0, optic)), path, ident)  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(telescoped_)  #185 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _traverse_where(  #195 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #196 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.List[T.Any]], bool],  #197 (line in Coconut source)
    w: Cofree[T.Any]  #198 (line in Coconut source)
    ) -> T.Any:  #199 (line in Coconut source)
    _coconut_where_below_0 = traverse(_coconut_partial(_traverse_where, func, pred), w.tail)  #204 (line in Coconut source)


    if pred(list(toList(w.tail))):  #201 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Cofree, func(w.head), _coconut_where_below_0)  #201 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda tail: Cofree(w.head, tail), _coconut_where_below_0)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traverse_where)  #195 (line in Coconut source)


__all__ = [  #207 (line in Coconut source)
    "LazyTail",  #208 (line in Coconut source)
    "Cofree",  #209 (line in Coconut source)
    "unwrap",  #210 (line in Coconut source)
    "section",  #211 (line in Coconut source)
    "coiter",  #212 (line in Coconut source)
    "coiterW",  #213 (line in Coconut source)
    "unfold",  #214 (line in Coconut source)
    "unfoldM",  #215 (line in Coconut source)
    "hoistCofree",  #216 (line in Coconut source)
    "telescoped",  #217 (line in Coconut source)
    "telescoped_",  #218 (line in Coconut source)
    "leaves",  #219 (line in Coconut source)
    "shoots"]  #220 (line in Coconut source)
