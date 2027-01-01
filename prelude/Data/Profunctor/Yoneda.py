#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa585cd14

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.Control.Category import andThen  #10 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #11 (line in Coconut source)
from prelude.Data.Profunctor import rmap  #11 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #12 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #12 (line in Coconut source)


class Yoneda(_coconut.NamedTuple("Yoneda", [("runYoneda", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]),  #15 (line in Coconut source)
    Within, Rmapped, Wrapper):  #17 (line in Coconut source)
    """
    newtype Yoneda p a b = Yoneda {runYoneda :: forall x y. (x -> a) -> (b -> y) -> p x y}
    """  #20 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('runYoneda',)  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        runYoneda: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runYoneda,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #15 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #15 (line in Coconut source)
        __iter_getitem__ = None  #15 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #22 (line in Coconut source)
        return Yoneda(lambda l, r: self.runYoneda(_coconut_base_compose(l, (f, 0, False)), _coconut_base_compose(g, (r, 0, False))))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #25 (line in Coconut source)
        return _coconut_tail_call_of(Yoneda.__bireturn__)(  #25 (line in Coconut source)
            func(self.__biextract__()))  #26 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #30 (line in Coconut source)
        return _coconut_tail_call_of(Yoneda.__bireturn__)(func)  #30 (line in Coconut source)


    def __andThen__(self, other: Yoneda) -> Yoneda:  #32 (line in Coconut source)
        return Yoneda(lambda l, r: (andThen)(self.runYoneda(l, ident), other.runYoneda(ident, r)))  #33 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #35 (line in Coconut source)
        return Yoneda(  #35 (line in Coconut source)
            lambda l, r: nat(self.runYoneda(l, r)))  #36 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(self.runYoneda)(ident, ident)  #39 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Yoneda], T.Any]) -> Yoneda:  #41 (line in Coconut source)
        return Yoneda(  #41 (line in Coconut source)
            lambda l, r: func(dimap(l, r, self)))  #42 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Yoneda:  #46 (line in Coconut source)
        return Yoneda(lambda l, r: dimap(l, r, p))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Yoneda]) -> Yoneda:  #48 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.__biextract__())  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runYoneda',))  #48 (line in Coconut source)

runYoneda = ((lambda _coconut_obj: _coconut_obj.runYoneda) if TYPE_CHECKING else _coconut.operator.attrgetter("runYoneda"))  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def extractYoneda(m: Yoneda) -> T.Any:  #54 (line in Coconut source)
    """
    extractYoneda :: Yoneda p a b -> p a b
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(m.__biextract__)()  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractYoneda)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def duplicateYoneda(m: Yoneda) -> Yoneda:  #61 (line in Coconut source)
    """
    duplicateYoneda :: Yoneda p a b -> Yoneda (Yoneda p) a b
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(Yoneda.__bireturn__)(m)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateYoneda)  #61 (line in Coconut source)


class Coyoneda(_coconut.NamedTuple("Coyoneda", [("before", '_coconut.typing.Callable[[T.Any], T.Any]'), ("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any')]),  #68 (line in Coconut source)
    Within, Rmapped):  #72 (line in Coconut source)
    """
    data Coyoneda p a b = forall x y. Coyoneda (a -> x) (y -> b) (p x y)
    """  #75 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('before', 'after', 'inner')  #68 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #68 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #68 (line in Coconut source)
        inner: T.Any  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after, inner,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #68 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #68 (line in Coconut source)
        __iter_getitem__ = None  #68 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #77 (line in Coconut source)
        return Coyoneda(_coconut_base_compose(f, (self.before, 0, False)), _coconut_base_compose(self.after, (g, 0, False)), self.inner)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #80 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(  #80 (line in Coconut source)
            func(self.__biextract__()))  #81 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #85 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(func)  #85 (line in Coconut source)


    def __andThen__(self, other: Coyoneda) -> Coyoneda:  #87 (line in Coconut source)
        return Coyoneda(  #88 (line in Coconut source)
            self.before,  #89 (line in Coconut source)
            other.after,  #90 (line in Coconut source)
            (andThen)(rmap(_coconut_base_compose(self.after, (other.before, 0, False)), self.inner), other.inner))  #91 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Coyoneda:  #94 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #94 (line in Coconut source)
            inner=nat(self.inner))  #95 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, self.inner)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __biextend__(  #100 (line in Coconut source)
        self,  #101 (line in Coconut source)
        func: _coconut.typing.Callable[[Coyoneda], T.Any]  #102 (line in Coconut source)
        ) -> Coyoneda:  #103 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(func(self))  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Coyoneda:  #106 (line in Coconut source)
        return _coconut_tail_call_of(returnCoyoneda)(p)  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Coyoneda]) -> Coyoneda:  #108 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #108 (line in Coconut source)
            self.before, self.after, func(self.inner))  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after', 'inner'))  #108 (line in Coconut source)

def returnCoyoneda(p: T.Any) -> Coyoneda:  #113 (line in Coconut source)
    """
    returnCoyoneda :: p a b -> Coyoneda p a b
    """  #116 (line in Coconut source)
    return Coyoneda(ident, ident, p)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnCoyoneda)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def joinCoyoneda(m: Coyoneda) -> Coyoneda:  #120 (line in Coconut source)
    """
    joinCoyoneda :: Coyoneda (Coyoneda p) a b -> Coyoneda p a b
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(m.__biextract__)()  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinCoyoneda)  #120 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "Yoneda",  #128 (line in Coconut source)
    "runYoneda",  #129 (line in Coconut source)
    "extractYoneda",  #130 (line in Coconut source)
    "duplicateYoneda",  #131 (line in Coconut source)
    "Coyoneda",  #132 (line in Coconut source)
    "returnCoyoneda",  #133 (line in Coconut source)
    "joinCoyoneda"]  #134 (line in Coconut source)
