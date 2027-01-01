#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca39cb56

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Functor/Coyoneda.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Coyoneda (the kan-extensions package): anything of kind * -> *
as a Functor, by keeping the function to map with beside it. It's how to make
a Free monad from instructions without a Functor instance:

    data Say(text: str)                   # no __fmap__

    say = text => liftF(liftCoyoneda(Say(text)))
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import alt  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import empty  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import liftA2  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.Control.Comonad import extend  #16 (line in Coconut source)
from prelude.Control.Comonad import extract  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #17 (line in Coconut source)
from prelude.Data.Functor.Kan.Lan import Lan  #18 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #19 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulate  #19 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Coyoneda(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Coyoneda", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("value", 'T.Any')])):  #22 (line in Coconut source)
        pass  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_data_fields_Coyoneda = _coconut.NamedTuple("Coyoneda", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("value", 'T.Any')])  #22 (line in Coconut source)
class Coyoneda(_coconut_data_fields_Coyoneda, Monadic[T.Any]):  #22 (line in Coconut source)
    """
    data Coyoneda f a = forall b. Coyoneda (b -> a) (f b)
    -- a Functor for any f, and everything else that f is
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('func', 'value')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #22 (line in Coconut source)
        value: T.Any  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, value,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #28 (line in Coconut source)
        return Coyoneda(  #28 (line in Coconut source)
            _coconut_base_compose(self.func, (func, 0, False)), self.value)  #29 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def __pure__(x: T.Any) -> Coyoneda:  #33 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(pure(x))  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __ap__(self, other: Coyoneda) -> Coyoneda:  #35 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(  #36 (line in Coconut source)
            liftA2(lambda f, x: self.func(f)(other.func(x)), self.value, other.value))  #37 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Coyoneda]) -> Coyoneda:  #40 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(  #41 (line in Coconut source)
            bind(self.value, lambda x: lowerCoyoneda((asTypeOf)(func(self.func(x)), self))))  #42 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __empty__() -> Coyoneda:  #46 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(empty)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __alt__(self, other: Coyoneda) -> Coyoneda:  #48 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(  #48 (line in Coconut source)
            alt(lowerCoyoneda(self), lowerCoyoneda(other)))  #49 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __lift__(m: T.Any) -> Coyoneda:  #53 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(m)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __extract__(self) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(extract(self.value))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[Coyoneda], T.Any]) -> Coyoneda:  #57 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(extend(lambda w: func(Coyoneda(self.func, w)), self.value))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __lower__(self) -> T.Any:  #60 (line in Coconut source)
        return _coconut_tail_call_of(lowerCoyoneda)(self)  #60 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #62 (line in Coconut source)
        return map(self.func, toList(self.value))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(liftCoyoneda, traverse(_coconut_base_compose(self.func, (func, 0, False)), self.value))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(  #67 (line in Coconut source)
            index(self.value, position))  #68 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #71 (line in Coconut source)
        return _coconut_tail_call_of(liftCoyoneda)(  #71 (line in Coconut source)
            tabulate(self.value, func))  #72 (line in Coconut source)

    # (without a Functor instance, only the same instruction with the same function is equal)

    def __eq__(self, other: object) -> bool:  #76 (line in Coconut source)
        return (_coconut.isinstance)(other, Coyoneda) and (  #77 (line in Coconut source)
            self.value == other.value  #78 (line in Coconut source)
            if self.func is other.func  #79 (line in Coconut source)
            else lowerCoyoneda(self) == lowerCoyoneda(other))  #80 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #83 (line in Coconut source)
        return lowerCoyoneda(self) < lowerCoyoneda(other)  #83 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #85 (line in Coconut source)
        return lowerCoyoneda(self) <= lowerCoyoneda(other)  #85 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #87 (line in Coconut source)
        return lowerCoyoneda(self) > lowerCoyoneda(other)  #87 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #89 (line in Coconut source)
        return lowerCoyoneda(self) >= lowerCoyoneda(other)  #89 (line in Coconut source)


    def __hash__(self) -> int:  #91 (line in Coconut source)
        return hash(Coyoneda)  #91 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #93 (line in Coconut source)
        _coconut_where_shown_0 = "liftCoyoneda " + showsPrec(11, lowerCoyoneda(self))("")  #95 (line in Coconut source)

        return lambda s: (f"({_coconut_where_shown_0})" if d > 10 else _coconut_where_shown_0) + s  #94 (line in Coconut source)


    def __repr__(self) -> str:  #97 (line in Coconut source)
        return f"Coyoneda(..., {self.value!r})"  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'value'))  #97 (line in Coconut source)

def liftCoyoneda(xs: T.Any) -> Coyoneda:  #100 (line in Coconut source)
    """
    liftCoyoneda :: f a -> Coyoneda f a
    """  #103 (line in Coconut source)
    return Coyoneda(ident, xs)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCoyoneda)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def lowerCoyoneda(m: Coyoneda) -> T.Any:  #107 (line in Coconut source)
    """
    lowerCoyoneda :: Functor f => Coyoneda f a -> f a
    """  #110 (line in Coconut source)
    if m.func is ident:  #111 (line in Coconut source)
        return m.value  #111 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(m.func, m.value)  #111 (line in Coconut source)


#: lowerM :: Monad f => Coyoneda f a -> f a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerCoyoneda)  #107 (line in Coconut source)


lowerM = lowerCoyoneda  #115 (line in Coconut source)


def hoistCoyoneda(nat: _coconut.typing.Callable[[T.Any], T.Any], m: Coyoneda) -> Coyoneda:  #118 (line in Coconut source)
    """
    hoistCoyoneda :: (forall a. f a -> g a) -> Coyoneda f b -> Coyoneda g b
    """  #121 (line in Coconut source)
    return Coyoneda(m.func, nat(m.value))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistCoyoneda)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def coyonedaToLan(m: Coyoneda) -> Lan:  #125 (line in Coconut source)
    """
    coyonedaToLan :: Coyoneda f a -> Lan Identity f a
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(Lan)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), (m.func, 0, False)), m.value)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coyonedaToLan)  #125 (line in Coconut source)


def lanToCoyoneda(m: Lan) -> Coyoneda:  #132 (line in Coconut source)
    """
    lanToCoyoneda :: Lan Identity f a -> Coyoneda f a
    """  #135 (line in Coconut source)
    return Coyoneda(_coconut_base_compose(Identity, (m.func, 0, False)), m.value)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lanToCoyoneda)  #132 (line in Coconut source)


__all__ = [  #139 (line in Coconut source)
    "Coyoneda",  #140 (line in Coconut source)
    "liftCoyoneda",  #141 (line in Coconut source)
    "lowerCoyoneda",  #142 (line in Coconut source)
    "lowerM",  #143 (line in Coconut source)
    "hoistCoyoneda",  #144 (line in Coconut source)
    "coyonedaToLan",  #145 (line in Coconut source)
    "lanToCoyoneda"]  #146 (line in Coconut source)
