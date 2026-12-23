#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9bf368d7

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Profunctor/Yoneda.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Yoneda (the profunctors package): profunctors that put
together what's done to them, and do it at the end (Yoneda), and anything as
a profunctor (Coyoneda).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.Control.Category import andThen  #10 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #11 (line in Coconut source)
from prelude.Data.Profunctor import rmap  #11 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #12 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #12 (line in Coconut source)


class Yoneda(_coconut.typing.NamedTuple("Yoneda", [("runYoneda", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), Within, Rmapped, Wrapper):  #15 (line in Coconut source)
    """
    newtype Yoneda p a b = Yoneda {runYoneda :: forall x y. (x -> a) -> (b -> y) -> p x y}
    """  #18 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('runYoneda',)  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        runYoneda: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runYoneda,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #20 (line in Coconut source)
        return Yoneda(lambda l, r: self.runYoneda(_coconut_base_compose(l, (f, 0, False)), _coconut_base_compose(g, (r, 0, False))))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #23 (line in Coconut source)
        return _coconut_tail_call_of(Yoneda.__bireturn__)(func(self.__biextract__()))  #23 (line in Coconut source)


    @staticmethod  #25 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #26 (line in Coconut source)
        return _coconut_tail_call_of(Yoneda.__bireturn__)(func)  #26 (line in Coconut source)


    def __andThen__(self, other: Yoneda) -> Yoneda:  #28 (line in Coconut source)
        return Yoneda(lambda l, r: (andThen)(self.runYoneda(l, ident), other.runYoneda(ident, r)))  #29 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #31 (line in Coconut source)
        return Yoneda(lambda l, r: nat(self.runYoneda(l, r)))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(self.runYoneda)(ident, ident)  #33 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Yoneda], T.Any]) -> Yoneda:  #35 (line in Coconut source)
        return Yoneda(lambda l, r: func(dimap(l, r, self)))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Yoneda:  #38 (line in Coconut source)
        return Yoneda(lambda l, r: dimap(l, r, p))  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Yoneda]) -> Yoneda:  #40 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.__biextract__())  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runYoneda',))  #40 (line in Coconut source)

runYoneda = ((lambda _coconut_obj: _coconut_obj.runYoneda) if TYPE_CHECKING else _coconut.operator.attrgetter("runYoneda"))  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def extractYoneda(m: Yoneda) -> T.Any:  #46 (line in Coconut source)
    """
    extractYoneda :: Yoneda p a b -> p a b
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(m.__biextract__)()  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractYoneda)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def duplicateYoneda(m: Yoneda) -> Yoneda:  #53 (line in Coconut source)
    """
    duplicateYoneda :: Yoneda p a b -> Yoneda (Yoneda p) a b
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(Yoneda.__bireturn__)(m)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateYoneda)  #53 (line in Coconut source)


class Coyoneda(_coconut.typing.NamedTuple("Coyoneda", [("before", '_coconut.typing.Callable[[T.Any], T.Any]'), ("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any')]), Within, Rmapped):  #60 (line in Coconut source)
    """
    data Coyoneda p a b = forall x y. Coyoneda (a -> x) (y -> b) (p x y)
    """  #63 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('before', 'after', 'inner')  #60 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #60 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #60 (line in Coconut source)
        inner: T.Any  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after, inner,) = _coconut.data_field_getters(3)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #65 (line in Coconut source)
        return Coyoneda(_coconut_base_compose(f, (self.before, 0, False)), _coconut_base_compose(self.after, (g, 0, False)), self.inner)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #68 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(func(self.__biextract__()))  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #71 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(func)  #71 (line in Coconut source)


    def __andThen__(self, other: Coyoneda) -> Coyoneda:  #73 (line in Coconut source)
        return Coyoneda(self.before, other.after, (andThen)(rmap(_coconut_base_compose(self.after, (other.before, 0, False)), self.inner), other.inner))  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #76 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(inner=nat(self.inner))  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, self.inner)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __biextend__(self, func: _coconut.typing.Callable[[Coyoneda], T.Any]) -> Coyoneda:  #80 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(func(self))  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Coyoneda:  #83 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(p)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Coyoneda]) -> Coyoneda:  #85 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, func(self.inner))  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after', 'inner'))  #85 (line in Coconut source)

def returnCoyoneda(p: T.Any) -> Coyoneda:  #88 (line in Coconut source)
    """
    returnCoyoneda :: p a b -> Coyoneda p a b
    """  #91 (line in Coconut source)
    return Coyoneda(ident, ident, p)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnCoyoneda)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def joinCoyoneda(m: Coyoneda) -> Coyoneda:  #95 (line in Coconut source)
    """
    joinCoyoneda :: Coyoneda (Coyoneda p) a b -> Coyoneda p a b
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(m.__biextract__)()  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinCoyoneda)  #95 (line in Coconut source)


__all__ = [  #102 (line in Coconut source)
    "Yoneda",  #103 (line in Coconut source)
    "runYoneda",  #104 (line in Coconut source)
    "extractYoneda",  #105 (line in Coconut source)
    "duplicateYoneda",  #106 (line in Coconut source)
    "Coyoneda",  #107 (line in Coconut source)
    "returnCoyoneda",  #108 (line in Coconut source)
    "joinCoyoneda"]  #109 (line in Coconut source)
