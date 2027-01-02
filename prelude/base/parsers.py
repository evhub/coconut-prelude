#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca6c2050

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/parsers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What lets parsers be used in a monad transformer over them, as MonadParsec's
instances for StateT, ReaderT, and the like do in Haskell. (Only
Text.Megaparsec's parsers work this way: as in Haskell, Text.Parsec's have to
be lifted.)

In a transformer's do block, a parser lifts itself, and a combinator such as
try_ or many takes the transformer's actions too:

    @do
    async def item() -> StateT[int, Parsec, int]:
        n = await decimal
        await modify((.+n))
        return pure(n)

    runStateT(sepBy(item(), char(",")), 0)

A parser that starts such a block is only a parser until its continuation
returns an action like modify's. Such an open parser (is_open) is rebuilt in
the transformer, while any other is lifted as it is, which is much faster.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import asTypeOf  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.classes import ByType  #25 (line in Coconut source)
from prelude.base.classes import Deferred  #25 (line in Coconut source)
from prelude.base.classes import DeferredBind  #25 (line in Coconut source)
from prelude.base.classes import Empty  #25 (line in Coconut source)
from prelude.base.classes import Fail  #25 (line in Coconut source)
from prelude.base.classes import Generalizable  #25 (line in Coconut source)
from prelude.base.classes import Mempty  #25 (line in Coconut source)
from prelude.base.classes import Polymorphic  #25 (line in Coconut source)
from prelude.base.classes import Pure  #25 (line in Coconut source)
from prelude.base.instances import defines  #40 (line in Coconut source)
from prelude.base.instances import method  #40 (line in Coconut source)
from prelude.base.types import Left  #41 (line in Coconut source)
from prelude.base.types import Right  #41 (line in Coconut source)
from prelude.base.types import either  #41 (line in Coconut source)
from prelude.base.types import maybe  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftBaseWith  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #42 (line in Coconut source)


class Liftable(Generalizable):  #51 (line in Coconut source)
    """
    Base class of parsers, which define __within__(example): the same parser as
    an action of the transformer that example is an action of.
    """  #55 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)

    def generalize(self) -> T.Any:  #58 (line in Coconut source)
        return AnyParser(self)  #58 (line in Coconut source)


    def __within__(self, example: T.Any) -> T.Any:  #60 (line in Coconut source)
        raise NotImplementedError  #61 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #61 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

class AnyParser(_coconut.collections.namedtuple("AnyParser", ('parser',)), Polymorphic):  #64 (line in Coconut source)
    """A parser that might be used in a transformer over it."""  #65 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('parser',)  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #64 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #64 (line in Coconut source)
        __iter_getitem__ = None  #64 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #67 (line in Coconut source)
        if (defines)(example, "__lift__"):  #68 (line in Coconut source)
            return _coconut_tail_call_of(self.parser.__within__)(example)  #68 (line in Coconut source)
        return self.parser  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #72 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #72 (line in Coconut source)


    def __repr__(self) -> str:  #74 (line in Coconut source)
        return repr(self.parser)  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser',))  #74 (line in Coconut source)

def is_simple(p: T.Any) -> bool:  #77 (line in Coconut source)
    """Whether p is a placeholder that can't have a transformer's actions in it."""  #78 (line in Coconut source)
    return (isinstance)(p, (Pure, Fail, Empty, Mempty))  #79 (line in Coconut source)


# Each of these applies a combinator (func, from a parser to a parser) to an
#  action of a transformer over one, or to a placeholder for one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_simple)  #77 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _over(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], in_transformer: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #86 (line in Coconut source)
        """func(p) for a parser p, and in_transformer(p) for an action of a transformer."""  #86 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Liftable, _coconut.typing.cast(Liftable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #94 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_0):  #94 (line in Coconut source)
            _coconut_case_p_0 = p  #94 (line in Coconut source)
            return func(_coconut_case_p_0)  #94 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_1):  #95 (line in Coconut source)
            _coconut_case_p_1 = p  #95 (line in Coconut source)
            return ByType(name, lambda example: _over(name, func, in_transformer, (asTypeOf)(_coconut_case_p_1, example)))  #96 (line in Coconut source)
        # (a State action at the start of a block, for example)
        _coconut_case_instance_2 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_2):  #103 (line in Coconut source)
            _coconut_case_p_2 = p  #103 (line in Coconut source)
            return _over(name, func, in_transformer, _coconut_case_p_2.generalize())  #103 (line in Coconut source)
        _coconut_case_p_3 = p  #104 (line in Coconut source)
        if (defines)(_coconut_case_p_3, "__controlT__"):  #104 (line in Coconut source)
            return in_transformer(_coconut_case_p_3)  #104 (line in Coconut source)
        _coconut_case_p_4 = _coconut_sentinel  #105 (line in Coconut source)
        raise TypeError(f"{name}: expected a parser, but got {_coconut_case_p_4!r}")  #106 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 name, func, in_transformer, p', {"name": 'str', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "in_transformer": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'T.Any', "return": 'T.Any'})  #86 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """func(p) for a parser p, and in_transformer(p) for an action of a transformer."""  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #94 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, Liftable):  #94 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                func = _coconut_match_set_name_func  #94 (line in Coconut source)
                p = _coconut_match_set_name_p  #94 (line in Coconut source)

                return _coconut_tail_call_of(func)(p)  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #95 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #95 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #95 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #95 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #95 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_3  #95 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Polymorphic):  #95 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                name = _coconut_match_set_name_name  #95 (line in Coconut source)
                func = _coconut_match_set_name_func  #95 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #95 (line in Coconut source)
                p = _coconut_match_set_name_p  #95 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(name, lambda example: _over(name, func, in_transformer, (asTypeOf)(p, example)))  #96 (line in Coconut source)


        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #98 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #98 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #98 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #98 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #98 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_7  #98 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Generalizable):  #98 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_8  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                name = _coconut_match_set_name_name  #98 (line in Coconut source)
                func = _coconut_match_set_name_func  #98 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #98 (line in Coconut source)
                p = _coconut_match_set_name_p  #98 (line in Coconut source)

                return _coconut_tail_call_of(_over)(name, func, in_transformer, p.generalize())  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #104 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #104 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_9  #104 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_10  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #104 (line in Coconut source)
                p = _coconut_match_set_name_p  #104 (line in Coconut source)
                if (defines)(p, "__controlT__"):  #104 (line in Coconut source)

                    return _coconut_tail_call_of(in_transformer)(p)  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #105 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                name = _coconut_match_set_name_name  #105 (line in Coconut source)
                p = _coconut_match_set_name_p  #105 (line in Coconut source)

                raise TypeError(f"{name}: expected a parser, but got {p!r}")  #106 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




@_coconut_tco  #109 (line in Coconut source)
def over_stack(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #109 (line in Coconut source)
    """For a combinator that gives p's own result, such as try_."""  #110 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: (asTypeOf)(control(lambda run: func(run(q))), q), p)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_stack)  #109 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def over_recovery(  #114 (line in Coconut source)
    name: str,  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #116 (line in Coconut source)
    handler: T.Any,  #117 (line in Coconut source)
    p: T.Any  #118 (line in Coconut source)
    ) -> T.Any:  #119 (line in Coconut source)
    """For withRecovery: func(handler, p)."""  #120 (line in Coconut source)
    return _coconut_tail_call_of(_over)(  #121 (line in Coconut source)
        name,  #122 (line in Coconut source)
        _coconut_partial(func, handler),  #123 (line in Coconut source)
        lambda q: (asTypeOf)(control(lambda run: func(_coconut_base_compose(handler, (run, 0, False)), run(q))), q),  #124 (line in Coconut source)
        p)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_recovery)  #114 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def over_discarding(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #129 (line in Coconut source)
    """For a combinator that forgets what p did, such as notFollowedBy."""  #130 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: (asTypeOf)(liftBaseWith(lambda run: func(run(q))), q), p)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_discarding)  #129 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def over_looking(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #134 (line in Coconut source)
    """For lookAhead, which keeps p's result, but not its effects."""  #135 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: _layer(q, lambda run: (bind)(over_looking(name, func, run(q)),  #136 (line in Coconut source)
        (lambda state: maybe(pure(state), _coconut_base_compose(pure, (run, 0, False)), _result(q, state)))))  #137 (line in Coconut source)
        , p)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_looking)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def over_observing(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #141 (line in Coconut source)
    """For observing, which keeps p's effects only if it succeeds."""  #142 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: _layer(q, lambda run: (bind)(over_observing(name, func, run(q)), _coconut_lambda_partial(either,  #143 (line in Coconut source)
        lambda err: run(pure(Left(err))), lambda state: run(fmap(Right, _restored(q, state))))))  #144 (line in Coconut source)
        , p)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_observing)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def lift_whole(parser: T.Any, example: T.Any) -> T.Any:  #148 (line in Coconut source)
    return _coconut_tail_call_of(method(example, "__lift__"))(  #148 (line in Coconut source)
        parser)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift_whole)  #148 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "Liftable",  #154 (line in Coconut source)
    "AnyParser",  #155 (line in Coconut source)
    "is_simple",  #156 (line in Coconut source)
    "over_stack",  #157 (line in Coconut source)
    "over_recovery",  #158 (line in Coconut source)
    "over_discarding",  #159 (line in Coconut source)
    "over_looking",  #160 (line in Coconut source)
    "over_observing",  #161 (line in Coconut source)
    "lift_whole"]  #162 (line in Coconut source)
