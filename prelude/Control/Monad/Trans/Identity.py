#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd945b5a7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Identity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Identity: the identity monad transformer, which adds
nothing to the inner monad (useful as a base case, and for changing an
action's type without changing its meaning).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import ap  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.foldable import toList  #20 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.newtype import Wrapper  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.Control.Comonad import capply  #23 (line in Coconut source)
from prelude.Control.Comonad import extend  #23 (line in Coconut source)
from prelude.Control.Comonad import extract  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #24 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_IdentityT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('runIdentityT',)  #27 (line in Coconut source)
        def __new__(cls, runIdentityT: 'T.Any') -> 'IdentityT[_coconut.typing.Any, _coconut.typing.Any]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def runIdentityT(self) -> 'T.Any':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_IdentityT(_coconut.NamedTuple("IdentityT", [("runIdentityT", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class IdentityT(_coconut_data_fields_IdentityT[_coconut_typevar_M_0, _coconut_typevar_A_0], Wrapper, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    newtype IdentityT m a = IdentityT {runIdentityT :: m a}
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('runIdentityT',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        runIdentityT: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIdentityT,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)
    __record_syntax__ = False  #31 (line in Coconut source)

    def __fmap__(  #33 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> IdentityT[_coconut_typevar_M_0, _coconut_typevar_B_0]:  #34 (line in Coconut source)
        return IdentityT(  #33 (line in Coconut source)
            fmap(func, self.runIdentityT))  #34 (line in Coconut source)


    @classmethod  #37 (line in Coconut source)
    def __pure__(cls, x: _coconut_typevar_B_1) -> IdentityT[T.Any, _coconut_typevar_B_1]:  #38 (line in Coconut source)
        return IdentityT(pure(x))  #38 (line in Coconut source)


    def __ap__(self, other: IdentityT) -> IdentityT:  #40 (line in Coconut source)
        return IdentityT(  #40 (line in Coconut source)
            ap(self.runIdentityT, other.runIdentityT))  #41 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], IdentityT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> IdentityT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #44 (line in Coconut source)
        return IdentityT((bind)(self.runIdentityT, (lambda x: ((asTypeOf)(func(x), self)).runIdentityT)))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __empty__() -> IdentityT:  #48 (line in Coconut source)
        return IdentityT(empty)  #48 (line in Coconut source)


    def __alt__(self, other: IdentityT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> IdentityT[_coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #50 (line in Coconut source)
        return IdentityT(  #50 (line in Coconut source)
            alt(self.runIdentityT, other.runIdentityT))  #51 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __lift__(m: T.Any) -> IdentityT:  #55 (line in Coconut source)
        return IdentityT(m)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __liftIO__(io: T.Any) -> IdentityT:  #58 (line in Coconut source)
        return IdentityT(liftIO(io))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __controlT__(func: T.Any) -> IdentityT:  #61 (line in Coconut source)
        return IdentityT(  #61 (line in Coconut source)
            func(lambda m: ((asTypeOf)(m, IdentityT(None))).runIdentityT))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #66 (line in Coconut source)

    # (and a comonad transformer)


    @_coconut_tco  #70 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_A_0:  #70 (line in Coconut source)
        return _coconut_tail_call_of(extract)(self.runIdentityT)  #70 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IdentityT:  #72 (line in Coconut source)
        return IdentityT(  #72 (line in Coconut source)
            extend(_coconut_base_compose(IdentityT, (func, 0, False)), self.runIdentityT))  #73 (line in Coconut source)


    def __capply__(self, other: IdentityT) -> IdentityT:  #76 (line in Coconut source)
        return IdentityT(  #76 (line in Coconut source)
            capply(self.runIdentityT, other.runIdentityT))  #77 (line in Coconut source)


    def __lower__(self) -> T.Any:  #80 (line in Coconut source)
        return self.runIdentityT  #80 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> IdentityT:  #82 (line in Coconut source)
        return IdentityT(  #82 (line in Coconut source)
            nat(self.runIdentityT))  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.runIdentityT)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #88 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #88 (line in Coconut source)
            IdentityT, traverse(func, self.runIdentityT))  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIdentityT',))  #88 (line in Coconut source)

runIdentityT = ((lambda _coconut_obj: _coconut_obj.runIdentityT) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentityT"))  #93 (line in Coconut source)


def mapIdentityT(func: _coconut.typing.Callable[[T.Any], T.Any], m: IdentityT) -> IdentityT:  #96 (line in Coconut source)
    """
    mapIdentityT :: (m a -> n b) -> IdentityT m a -> IdentityT n b
    """  #99 (line in Coconut source)
    return IdentityT(func(m.runIdentityT))  #100 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (IdentityT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapIdentityT)  #96 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, IdentityT)  #107 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (IdentityT m) a
liftCatch = _coconut_partial(_lift_catch, IdentityT)  #110 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "IdentityT",  #114 (line in Coconut source)
    "runIdentityT",  #115 (line in Coconut source)
    "mapIdentityT",  #116 (line in Coconut source)
    "liftCallCC",  #117 (line in Coconut source)
    "liftCatch"]  #118 (line in Coconut source)
