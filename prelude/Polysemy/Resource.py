#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5331aa3

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Polysemy/Resource.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Resource (from the polysemy package): an effect for releasing
resources, whatever happens.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Control.Exception import bracket as _bracket  #9 (line in Coconut source)
from prelude.Control.Exception import bracketOnError as _bracket_on_error  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Data.Maybe import isJust  #12 (line in Coconut source)
from prelude.Polysemy.Final import bindS  #13 (line in Coconut source)
from prelude.Polysemy.Final import getInspectorS  #13 (line in Coconut source)
from prelude.Polysemy.Final import interpretFinal  #13 (line in Coconut source)
from prelude.Polysemy.Final import runS  #13 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #14 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #14 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #14 (line in Coconut source)
from prelude.Polysemy.Internal import bindT  #14 (line in Coconut source)
from prelude.Polysemy.Internal import getInspectorT  #14 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #14 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #14 (line in Coconut source)
from prelude.Polysemy.Internal import send  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
class Resource(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data Resource m a
    """  #29 (line in Coconut source)


class Bracket(_coconut.NamedTuple("Bracket", [("acquire", 'Action[T.Any]'), ("release", '_coconut.typing.Callable[[T.Any], Action[T.Any]]'), ("use", '_coconut.typing.Callable[[T.Any], Action[T.Any]]')]),  #32 (line in Coconut source)
    Resource[T.Any]):  #36 (line in Coconut source)
    """Bracket :: m a -> (a -> m c) -> (a -> m b) -> Resource m b"""  #37 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('acquire', 'release', 'use')  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        acquire: Action[T.Any]  #32 (line in Coconut source)
        release: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #32 (line in Coconut source)
        use: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acquire, release, use,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acquire', 'release', 'use'))  #32 (line in Coconut source)

class BracketOnError(_coconut.NamedTuple("BracketOnError", [("acquire", 'Action[T.Any]'), ("release", '_coconut.typing.Callable[[T.Any], Action[T.Any]]'), ("use", '_coconut.typing.Callable[[T.Any], Action[T.Any]]')]),  #40 (line in Coconut source)
    Resource[T.Any]):  #44 (line in Coconut source)
    """BracketOnError :: m a -> (a -> m c) -> (a -> m b) -> Resource m b"""  #45 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('acquire', 'release', 'use')  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        acquire: Action[T.Any]  #40 (line in Coconut source)
        release: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #40 (line in Coconut source)
        use: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acquire, release, use,) = _coconut.data_field_getters(3)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acquire', 'release', 'use'))  #40 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def bracket(  #48 (line in Coconut source)
    acquire: Action[_coconut_typevar_A_1],  #49 (line in Coconut source)
    release: _coconut.typing.Callable[[_coconut_typevar_A_1], Action[T.Any]],  #50 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut_typevar_A_1], Action[_coconut_typevar_B_0]]  #51 (line in Coconut source)
    ) -> Sem[_coconut_typevar_B_0]:  #52 (line in Coconut source)
    """
    bracket :: Member Resource r => Sem r a -> (a -> Sem r c) -> (a -> Sem r b) -> Sem r b
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(send)(Bracket(acquire, release, use))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def bracket_(before: Action[T.Any], after: Action[T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #59 (line in Coconut source)
    """
    bracket_ :: Member Resource r => Sem r a -> Sem r b -> Sem r c -> Sem r c
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def bracketOnError(  #66 (line in Coconut source)
    acquire: Action[_coconut_typevar_A_3],  #67 (line in Coconut source)
    release: _coconut.typing.Callable[[_coconut_typevar_A_3], Action[T.Any]],  #68 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut_typevar_A_3], Action[_coconut_typevar_B_1]]  #69 (line in Coconut source)
    ) -> Sem[_coconut_typevar_B_1]:  #70 (line in Coconut source)
    """
    bracketOnError :: Member Resource r => Sem r a -> (a -> Sem r c) -> (a -> Sem r b) -> Sem r b
    -- like bracket, but only releases the resource if there's an error
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(send)(BracketOnError(acquire, release, use))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #66 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def finally_(m: Action[_coconut_typevar_A_4], after: Action[T.Any]) -> Sem[_coconut_typevar_A_4]:  #78 (line in Coconut source)
    """
    finally :: Member Resource r => Sem r a -> Sem r b -> Sem r a
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(Sem.__pure__(()), lambda _: after, lambda _: m)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #78 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def onException(m: Action[_coconut_typevar_A_5], after: Action[T.Any]) -> Sem[_coconut_typevar_A_5]:  #85 (line in Coconut source)
    """
    onException :: Member Resource r => Sem r a -> Sem r b -> Sem r a
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(Sem.__pure__(()), lambda _: after, lambda _: m)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #85 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def runResource(m: Action[_coconut_typevar_A_6]) -> Sem[_coconut_typevar_A_6]:  #92 (line in Coconut source)
    """
    runResource :: forall r a. Sem (Resource ': r) a -> Sem r a
    -- releases resources after errors of the effects that are interpreted
    --  before this one, but not after exceptions
    """  #97 (line in Coconut source)

    @do  #99 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "Bracket": lambda: not TYPE_CHECKING and Bracket, "BracketOnError": lambda: not TYPE_CHECKING and BracketOnError, "Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #100 (line in Coconut source)
    async def handler(op: _coconut.typing.Union[Bracket, BracketOnError]) -> Sem[T.Any]:  #100 (line in Coconut source)
        acquire = await runT(op.acquire)  #101 (line in Coconut source)
        release = await bindT(op.release)  #102 (line in Coconut source)
        use = await bindT(op.use)  #103 (line in Coconut source)
        inspector = await getInspectorT  #104 (line in Coconut source)
        resource = await runResource(acquire)  #105 (line in Coconut source)
        result = await runResource(use(resource))  #106 (line in Coconut source)
        fine = (_coconut.isinstance)(op, BracketOnError) and isJust(inspector.inspect(result))  #107 (line in Coconut source)
        return Sem.__pure__(result) if fine else runResource(release(resource)).__fmap__(  #108 (line in Coconut source)
            const(result))  #109 (line in Coconut source)


    return _coconut_tail_call_of(interpretH)(Resource, handler, m)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runResource)  #92 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def resourceToIOFinal(m: Action[_coconut_typevar_A_7]) -> Sem[_coconut_typevar_A_7]:  #115 (line in Coconut source)
    """
    resourceToIOFinal :: Member (Final IO) r => Sem (Resource ': r) a -> Sem r a
    -- releases resources after anything
    """  #119 (line in Coconut source)

    @do  #121 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "Bracket": lambda: not TYPE_CHECKING and Bracket, "BracketOnError": lambda: not TYPE_CHECKING and BracketOnError, "Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #122 (line in Coconut source)
    async def handler(op: _coconut.typing.Union[Bracket, BracketOnError]) -> Sem[T.Any]:  #122 (line in Coconut source)
        acquire = await runS(op.acquire)  #123 (line in Coconut source)
        release = await bindS(op.release)  #124 (line in Coconut source)
        use = await bindS(op.use)  #125 (line in Coconut source)
        inspector = await getInspectorS  #126 (line in Coconut source)

        # (an error of an effect that's been interpreted already is a result here)
        @_coconut_tco  #129 (line in Coconut source)
        def used(resource: T.Any) -> IO[T.Any]:  #129 (line in Coconut source)
            return _coconut_tail_call_of(use(resource).__bind__)(lambda result: (  #130 (line in Coconut source)
                IO.__pure__(result)  #131 (line in Coconut source)
                if isJust(inspector.inspect(result))  #132 (line in Coconut source)
                else release(resource).__fmap__(const(result))))  #133 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(used, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #129 (line in Coconut source)


        return Sem.__pure__(  #136 (line in Coconut source)
            _bracket_on_error(acquire, release, used)  #137 (line in Coconut source)
            if (_coconut.isinstance)(op, BracketOnError)  #138 (line in Coconut source)
            else _bracket(acquire, release, use))  #139 (line in Coconut source)


    return _coconut_tail_call_of(interpretFinal)(Resource, handler, m)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceToIOFinal)  #115 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "Resource",  #146 (line in Coconut source)
    "Bracket",  #147 (line in Coconut source)
    "BracketOnError",  #148 (line in Coconut source)
    "bracket",  #149 (line in Coconut source)
    "bracket_",  #150 (line in Coconut source)
    "bracketOnError",  #151 (line in Coconut source)
    "finally_",  #152 (line in Coconut source)
    "onException",  #153 (line in Coconut source)
    "runResource",  #154 (line in Coconut source)
    "resourceToIOFinal"]  #155 (line in Coconut source)
