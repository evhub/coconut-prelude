#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73d72c3c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Catch/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Catch: Control.Exception's functions, for any monad that can
hold an exception (as in the exceptions package):

    MonadThrow   throwM
    MonadCatch   catch, handle, try_, catches, onException, ...
    MonadMask    mask, generalBracket, bracket, finally_, ...

IO is all three, as are STM (which can only be interrupted between
transactions) and Either with an exception in its Left. So is any stack of
monad transformers over one of them, except for ContT and LogicT, whose
continuations could run the end of a bracket any number of times. Maybe,
lists, and Expecteds are just MonadThrows. As in Control.Exception, the
annotation on a handler's parameter says which exceptions it catches.

An ExceptT or a MaybeT over IO has two ways to fail: catch only sees
exceptions, not Lefts or Nothings (use catchError for those), but bracket
and finally_ release their resource either way.

Instances: a static __throwM__(exc) method; __catch__(self, handler), which
passes the handler every BaseException; and, for MonadMask, the static
methods __mask__(body) and __uninterruptibleMask__(body), and optionally
__generalBracket__(self, release, use). Transformers without them lift them
to their inner monad (see Control.Monad.Trans.Control).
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.classes import Generalizable  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import fmap  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import bind  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import seqM  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import pure  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import asTypeOf  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Polymorphic  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Pure as _Pure  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Deferred  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import ByType  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import is_expected  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import noInstance  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.io import IO  #45 (line in Coconut source)
from prelude.base.io import asIO  #45 (line in Coconut source)
from prelude.base.types import Left  #46 (line in Coconut source)
from prelude.base.types import Right  #46 (line in Coconut source)
from prelude.base.types import Maybe  #46 (line in Coconut source)
from prelude.base.types import Just  #46 (line in Coconut source)
from prelude.base.types import Nothing  #46 (line in Coconut source)
from prelude.base.types import nothing  #46 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #47 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #48 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #48 (line in Coconut source)
from prelude.Control.Monad.STM import _catch as _catch_stm  #48 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #49 (line in Coconut source)
import prelude.Control.Exception as _E  #50 (line in Coconut source)
from prelude.Control.Exception import SomeException  #51 (line in Coconut source)
from prelude.Control.Exception import IOError  #51 (line in Coconut source)
from prelude.Control.Exception import Handler  #51 (line in Coconut source)
from prelude.Control.Exception import toException  #51 (line in Coconut source)
from prelude.Control.Exception import fromException  #51 (line in Coconut source)
from prelude.Control.Exception import displayException  #51 (line in Coconut source)
from prelude.Control.Exception import _catch_just  #51 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #51 (line in Coconut source)


# The classes:


class MonadThrow(T.Protocol):  #66 (line in Coconut source)
    """
    class Monad m => MonadThrow m where
        throwM :: Exception e => e -> m a
    """  #70 (line in Coconut source)
    @staticmethod  #71 (line in Coconut source)
    def __throwM__(exc: BaseException, /) -> T.Any:  #72 (line in Coconut source)
        ...  #72 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #72 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

class MonadCatch(MonadThrow, T.Protocol):  #75 (line in Coconut source)
    """
    class MonadThrow m => MonadCatch m where
        catch :: Exception e => m a -> (e -> m a) -> m a
    """  #79 (line in Coconut source)
    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any], /) -> T.Any:  #80 (line in Coconut source)
        ...  #80 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #80 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

class MonadMask(MonadCatch, T.Protocol):  #83 (line in Coconut source)
    """
    class MonadCatch m => MonadMask m where
        mask :: ((forall a. m a -> m a) -> m b) -> m b
        uninterruptibleMask :: ((forall a. m a -> m a) -> m b) -> m b
        generalBracket :: m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    """  #89 (line in Coconut source)
    @staticmethod  #90 (line in Coconut source)
    def __mask__(body: T.Any, /) -> T.Any:  #91 (line in Coconut source)
        ...  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    def __uninterruptibleMask__(body: T.Any, /) -> T.Any:  #94 (line in Coconut source)
        ...  #94 (line in Coconut source)


    def __generalBracket__(self, release: T.Any, use: T.Any, /) -> T.Any:  #96 (line in Coconut source)
        ...  #96 (line in Coconut source)


    # Throwing:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #96 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def _throw_at(exc: BaseException, example: T.Any) -> T.Any:  #102 (line in Coconut source)

        _coconut_case_example_0 = example  #104 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__throwM__"):  #107 (line in Coconut source)
            return method(_coconut_case_example_0, "__throwM__")(exc)  #108 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #109 (line in Coconut source)
            return _E.throwIO(exc)  #109 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_1):  #110 (line in Coconut source)
            return throwSTM(exc)  #110 (line in Coconut source)
        _coconut_case_item_0 = example  #111 (line in Coconut source)
        if _coconut.bool():  #111 (line in Coconut source)
            return Left(exc)  #111 (line in Coconut source)
        _coconut_case_item_1 = example  #112 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            return nothing  #112 (line in Coconut source)
        _coconut_case_item_2 = example  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #113 (line in Coconut source)
            return type(_coconut_case_example_1)(error=exc)  #113 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #114 (line in Coconut source)
        if (defines)(_coconut_case_example_2, "__lift__"):  #117 (line in Coconut source)
            return method(_coconut_case_example_2, "__lift__")(throwM(exc))  #118 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  #119 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_example_3, list) or _is_plain_tuple(_coconut_case_example_3):  #122 (line in Coconut source)
            return type(_coconut_case_example_3)()  #123 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #124 (line in Coconut source)
        return noInstance("MonadThrow", _coconut_case_example_4)  #124 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 exc, example', {"exc": 'BaseException', "example": 'T.Any', "return": 'T.Any'})  #102 (line in Coconut source)
    def _throw_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #104 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_0  #104 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #104 (line in Coconut source)
                example = _coconut_match_set_name_example  #104 (line in Coconut source)
                if (defines)(example, "__throwM__"):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__throwM__"))(exc)  #108 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #109 (line in Coconut source)

                return _coconut_tail_call_of(_E.throwIO)(exc)  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], STM):  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #110 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(exc)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #111 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #111 (line in Coconut source)

                return _coconut_tail_call_of(Left)(exc)  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2:  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)

                return nothing  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #113 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #113 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_2  #113 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #113 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #113 (line in Coconut source)
                example = _coconut_match_set_name_example  #113 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=exc)  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #114 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #114 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4  #114 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #114 (line in Coconut source)
                example = _coconut_match_set_name_example  #114 (line in Coconut source)
                if (defines)(example, "__lift__"):  #117 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(throwM(exc))  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #119 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                example = _coconut_match_set_name_example  #119 (line in Coconut source)
                if (_coconut.isinstance)(example, list) or _is_plain_tuple(example):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))()  #123 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #124 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                example = _coconut_match_set_name_example  #124 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadThrow", example)  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_at', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




class ThrowM(_coconut.collections.namedtuple("ThrowM", ('exc',)), Polymorphic):  #127 (line in Coconut source)
    """throwM(exc) before it knows what MonadThrow it's in."""  #128 (line in Coconut source)

    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('exc',)  #127 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #127 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #127 (line in Coconut source)
        __iter_getitem__ = None  #127 (line in Coconut source)

    @_coconut_tco  #130 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_throw_at)(self.exc, example)  #130 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #132 (line in Coconut source)
        return self  #132 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #134 (line in Coconut source)
        return self  #134 (line in Coconut source)


    def __repr__(self) -> str:  #136 (line in Coconut source)
        return f"throwM({self.exc!r})"  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #136 (line in Coconut source)

def throwM(exc: BaseException) -> T.Any:  #139 (line in Coconut source)
    """
    throwM :: (MonadThrow m, Exception e) => e -> m a
    """  #142 (line in Coconut source)
    return ThrowM(exc)  #143 (line in Coconut source)


# Catching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwM)  #139 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _catch_all(m: T.Any, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> T.Any:  #149 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #149 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if _coconut.isinstance(m, ThrowM):  #152 (line in Coconut source)
            _coconut_case_exc_0 = m.exc  #152 (line in Coconut source)
            return handler(_coconut_case_exc_0)  #152 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Pure, _coconut.typing.cast(_Pure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #153 (line in Coconut source)
            _coconut_case_m_0 = m  #153 (line in Coconut source)
            return _coconut_case_m_0  #153 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #154 (line in Coconut source)
            _coconut_case_m_1 = m  #154 (line in Coconut source)
            return Deferred(_coconut_case_m_1, _coconut_complex_partial(_catch_all, {1: handler}, 2, ()))  #154 (line in Coconut source)
        _coconut_case_m_2 = m  #155 (line in Coconut source)
        if (defines)(_coconut_case_m_2, "__catch__"):  #155 (line in Coconut source)
            return method(_coconut_case_m_2, "__catch__")(handler)  #155 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_4):  #156 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #156 (line in Coconut source)
            return IO(_coconut_partial(_catch_just, Just, _coconut_case_m_3, handler))  #156 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #157 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_5):  #157 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #157 (line in Coconut source)
            return STM(_coconut_partial(_catch_stm, BaseException, _coconut_case_m_4, handler))  #157 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Right, _coconut.typing.cast(Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_6):  #158 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #158 (line in Coconut source)
            return _coconut_case_m_5  #158 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(BaseException, _coconut.typing.cast(BaseException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.isinstance(m, Left) and _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_exc_1 = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(m))[0]  #162 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_7)  #162 (line in Coconut source)
            return (asTypeOf)(handler(_coconut_case_exc_1), Left(_coconut_case_exc_1))  #162 (line in Coconut source)
        _coconut_case_m_6 = _coconut_sentinel  #163 (line in Coconut source)
        if (defines)(_coconut_case_m_6, "__controlT__"):  #166 (line in Coconut source)
            return _layer(_coconut_case_m_6, lambda run: _catch_all(_running(run, _coconut_case_m_6), _coconut_base_compose(handler, (run, 0, False))))  #167 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_8):  #168 (line in Coconut source)
            _coconut_case_m_7 = _coconut_sentinel  #168 (line in Coconut source)
            return _catch_all(_coconut_case_m_7.generalize(), handler)  #168 (line in Coconut source)
        _coconut_case_m_8 = _coconut_sentinel  #169 (line in Coconut source)
        return noInstance("MonadCatch", _coconut_case_m_8)  #169 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[BaseException], T.Any]', "return": 'T.Any'})  #149 (line in Coconut source)
    def _catch_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #149 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ThrowM):  #152 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, ThrowM, 'ThrowM', 1)  #152 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_9  #152 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_10[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #152 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #152 (line in Coconut source)

                return _coconut_tail_call_of(handler)(exc)  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _Pure):  #153 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                m = _coconut_match_set_name_m  #153 (line in Coconut source)

                return m  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #154 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #154 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #154 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_12  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                m = _coconut_match_set_name_m  #154 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #154 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(_catch_all, {1: handler}, 2, ()))  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #155 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #155 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #155 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_14  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                m = _coconut_match_set_name_m  #155 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #155 (line in Coconut source)
                if (defines)(m, "__catch__"):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__catch__"))(handler)  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_1 = False  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #156 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, IO):  #156 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #156 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_16  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                m = _coconut_match_set_name_m  #156 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #156 (line in Coconut source)

                return _coconut_tail_call_of(IO)(_coconut_partial(_catch_just, Just, m, handler))  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #157 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #157 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, STM):  #157 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #157 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_18  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                m = _coconut_match_set_name_m  #157 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #157 (line in Coconut source)

                return _coconut_tail_call_of(STM)(_coconut_partial(_catch_stm, BaseException, m, handler))  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Right):  #158 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                m = _coconut_match_set_name_m  #158 (line in Coconut source)

                return m  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #159 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_20  #159 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and ((_coconut.isinstance)(_coconut_match_temp_21[0], BaseException)):  #159 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_21[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #159 (line in Coconut source)
                        _coconut_match_check_1 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Left, 'Left', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #159 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #159 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(handler(exc), Left(exc))  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #163 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #163 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_22  #163 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_23  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                m = _coconut_match_set_name_m  #163 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #163 (line in Coconut source)
                if (defines)(m, "__controlT__"):  #166 (line in Coconut source)

                    return _coconut_tail_call_of(_layer)(m, lambda run: _catch_all(_running(run, m), _coconut_base_compose(handler, (run, 0, False))))  #167 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #168 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #168 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Generalizable):  #168 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #168 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_25  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                m = _coconut_match_set_name_m  #168 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #168 (line in Coconut source)

                return _coconut_tail_call_of(_catch_all)(m.generalize(), handler)  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                m = _coconut_match_set_name_m  #169 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadCatch", m)  #169 (line in Coconut source)



        if not _coconut_match_check_1:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catch_all', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #149 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def _running(run: T.Any, m: T.Any) -> T.Any:  #172 (line in Coconut source)
    """run(m), where what's raised before there's an action is an action that throws it, as in Haskell."""  #173 (line in Coconut source)
    try:  #174 (line in Coconut source)
        return run(m)  #175 (line in Coconut source)
    except BaseException as exc:  #176 (line in Coconut source)
        return _coconut_tail_call_of(throwM)(exc)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _catch_type(exc_type: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #180 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: handler(exc) if (isinstance)(exc, exc_type) else throwM(exc))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_type)  #180 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def catch(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #184 (line in Coconut source)
    """
    catch :: (MonadCatch m, Exception e) => m a -> (e -> m a) -> m a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, handler)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    handle :: (MonadCatch m, Exception e) => (e -> m a) -> m a -> m a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, handler)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def catchAll(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #200 (line in Coconut source)
    """
    catchAll :: MonadCatch m => m a -> (SomeException -> m a) -> m a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(SomeException, m, handler)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAll)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def handleAll(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    handleAll :: MonadCatch m => (SomeException -> m a) -> m a -> m a
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(catchAll)(m, handler)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAll)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def catchIOError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #214 (line in Coconut source)
    """
    catchIOError :: MonadCatch m => m a -> (IOError -> m a) -> m a
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(OSError, m, handler)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIOError)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def handleIOError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #221 (line in Coconut source)
    """
    handleIOError :: MonadCatch m => (IOError -> m a) -> m a -> m a
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(catchIOError)(m, handler)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIOError)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #228 (line in Coconut source)
    """
    catchJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> (b -> m a) -> m a
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(pred), m, lambda exc: _handle_just(pred(exc), handler, exc))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #228 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _handle_just(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #235 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #235 (line in Coconut source)
            if _coconut.isinstance(selected, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(selected, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #235 (line in Coconut source)
                pass  #235 (line in Coconut source)
            else:  #235 (line in Coconut source)
                _coconut.match_must_be_total(selected)  #235 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut.isinstance(selected, Just):  #237 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Just)(selected))[0]  #237 (line in Coconut source)
            return handler(b)  #237 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #238 (line in Coconut source)
        if _coconut.is_instance(selected, _coconut_case_instance_9):  #238 (line in Coconut source)
            return throwM(exc)  #238 (line in Coconut source)


        raise _coconut.NotImplementedError  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('1 selected, handler, exc', {"selected": 'Maybe[T.Any]', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "exc": 'BaseException', "return": 'T.Any'})  #235 (line in Coconut source)
    def _handle_just(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("handler" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[1]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #237 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_27[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_2 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #237 (line in Coconut source)
                        _coconut_match_check_2 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, Just, 'Just', 1, ())  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                b = _coconut_match_set_name_b  #237 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #237 (line in Coconut source)

                return _coconut_tail_call_of(handler)(b)  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #238 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_29  #238 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_2 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #238 (line in Coconut source)
                        _coconut_match_check_2 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, Nothing, 'Nothing', 0, ())  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #238 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #238 (line in Coconut source)



        if not _coconut_match_check_2:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_just', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #235 (line in Coconut source)




@_coconut_tco  #241 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #241 (line in Coconut source)
    """
    handleJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> (b -> m a) -> m a -> m a
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, m, handler)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def catchIf(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #248 (line in Coconut source)
    """
    catchIf :: (MonadCatch m, Exception e) => (e -> Bool) -> m a -> (e -> m a) -> m a
    -- e.g. catchIf(isDoesNotExistError, readFile(path), const(pure("")))
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(  #253 (line in Coconut source)
        _handled_type(handler), m, lambda exc: handler(exc) if pred(exc) else throwM(exc))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIf)  #248 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def handleIf(pred: _coconut.typing.Callable[[T.Any], bool], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #258 (line in Coconut source)
    """
    handleIf :: (MonadCatch m, Exception e) => (e -> Bool) -> (e -> m a) -> m a -> m a
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(catchIf)(pred, m, handler)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIf)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def try_(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #265 (line in Coconut source)
    """
    try :: (MonadCatch m, Exception e) => m a -> m (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception)
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(exc_type, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #265 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any) -> T.Any:  #273 (line in Coconut source)
    """
    tryJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> m (Either b a)
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def catches(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #280 (line in Coconut source)
    """
    catches :: MonadCatch m => m a -> [Handler m a] -> m a
    -- handles an exception with the first handler that catches its type
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, _coconut_partial(_first_handler, tuple(handlers)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler[T.Any], ...], exc: BaseException) -> T.Any:  #288 (line in Coconut source)
    return _coconut_tail_call_of(next(  #289 (line in Coconut source)
        (h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))),  #290 (line in Coconut source)
        throwM)  #291 (line in Coconut source)
        )(exc)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def onException(m: T.Any, handler: T.Any) -> T.Any:  #295 (line in Coconut source)
    """
    onException :: MonadCatch m => m a -> m b -> m a
    -- runs handler and rethrows if m throws an exception (but not if it
    --  fails in some other way: see onError)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: (seqM)(handler, throwM(exc)))  #301 (line in Coconut source)


# Masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #295 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _mask_at(name: str, body: T.Any, example: T.Any) -> T.Any:  #307 (line in Coconut source)

        _coconut_case_body_0 = body  #309 (line in Coconut source)
        _coconut_case_example_5 = example  #309 (line in Coconut source)
        if (defines)(_coconut_case_example_5, f"__{name}__"):  #313 (line in Coconut source)
            return method(_coconut_case_example_5, f"__{name}__")(_coconut_case_body_0)  #314 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_10):  #315 (line in Coconut source)
            return getattr(_E, name)(  #315 (line in Coconut source)
                lambda restore: asIO(body(_coconut_base_compose(asIO, (restore, 0, False)))))  #316 (line in Coconut source)
        _coconut_case_item_4 = example  #318 (line in Coconut source)
        if _coconut.bool():  #318 (line in Coconut source)
            return body(ident)  #318 (line in Coconut source)
        _coconut_case_example_6 = _coconut_sentinel  #319 (line in Coconut source)
        _coconut_case_body_1 = body  #319 (line in Coconut source)
        if (defines)(_coconut_case_example_6, "__controlT__"):  #319 (line in Coconut source)
            return _layer(_coconut_case_example_6, lambda run: ByType(name, _coconut_lambda_partial(_mask_at, name, lambda restore:  #320 (line in Coconut source)
                run(_coconut_case_body_1(lambda m: _layer(_coconut_case_example_6, lambda run_there: restore(run_there(m))))))))  #321 (line in Coconut source)
        _coconut_case_example_7 = _coconut_sentinel  #323 (line in Coconut source)
        return noInstance("MonadMask", _coconut_case_example_7)  #323 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('0 name, body, example', {"name": 'str', "body": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #307 (line in Coconut source)
    def _mask_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_3:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #309 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #309 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #309 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31  #309 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_32  #309 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_3 = True  #309 (line in Coconut source)
            if _coconut_match_check_3:  #309 (line in Coconut source)
                name = _coconut_match_set_name_name  #309 (line in Coconut source)
                body = _coconut_match_set_name_body  #309 (line in Coconut source)
                example = _coconut_match_set_name_example  #309 (line in Coconut source)
                if (defines)(example, f"__{name}__"):  #313 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, f"__{name}__"))(body)  #314 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_3 = False  #309 (line in Coconut source)

        if not _coconut_match_check_3:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #315 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], IO):  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                name = _coconut_match_set_name_name  #315 (line in Coconut source)
                body = _coconut_match_set_name_body  #315 (line in Coconut source)

                return _coconut_tail_call_of(getattr(_E, name))(  #315 (line in Coconut source)
                    lambda restore: asIO(body(_coconut_base_compose(asIO, (restore, 0, False)))))  #316 (line in Coconut source)

        if not _coconut_match_check_3:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("body" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #318 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], (STM, Left, Right)):  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_3 = True  #318 (line in Coconut source)
            if _coconut_match_check_3:  #318 (line in Coconut source)
                body = _coconut_match_set_name_body  #318 (line in Coconut source)

                return _coconut_tail_call_of(body)(ident)  #318 (line in Coconut source)

        if not _coconut_match_check_3:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #319 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #319 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #319 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_34  #319 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_35  #319 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_3 = True  #319 (line in Coconut source)
            if _coconut_match_check_3:  #319 (line in Coconut source)
                name = _coconut_match_set_name_name  #319 (line in Coconut source)
                body = _coconut_match_set_name_body  #319 (line in Coconut source)
                example = _coconut_match_set_name_example  #319 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #319 (line in Coconut source)

                    return _coconut_tail_call_of(_layer)(example, lambda run: ByType(name, _coconut_lambda_partial(_mask_at, name, lambda restore:  #320 (line in Coconut source)
                        run(body(lambda m: _layer(example, lambda run_there: restore(run_there(m))))))))  #321 (line in Coconut source)
                else:  #319 (line in Coconut source)
                    _coconut_match_check_3 = False  #319 (line in Coconut source)

        if not _coconut_match_check_3:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #323 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_match_check_3:  #323 (line in Coconut source)
                example = _coconut_match_set_name_example  #323 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", example)  #323 (line in Coconut source)



        if _coconut_match_check_3 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mask_at', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




@_coconut_tco  #326 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #326 (line in Coconut source)
    """
    mask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("mask", _coconut_partial(_mask_at, "mask", body))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #326 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def mask_(m: T.Any) -> T.Any:  #335 (line in Coconut source)
    """
    mask_ :: MonadMask m => m a -> m a
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: m)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #342 (line in Coconut source)
    """
    uninterruptibleMask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("uninterruptibleMask", _coconut_partial(_mask_at, "uninterruptibleMask", body))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def uninterruptibleMask_(m: T.Any) -> T.Any:  #349 (line in Coconut source)
    """
    uninterruptibleMask_ :: MonadMask m => m a -> m a
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: m)  #353 (line in Coconut source)


# Brackets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #349 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #359 (line in Coconut source)
class _coconut_union_ExitCase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #359 (line in Coconut source)
    """
    data ExitCase a = ExitCaseSuccess a | ExitCaseException SomeException | ExitCaseAbort
    -- how the use of a resource ended: ExitCaseAbort is for failures that
    --  aren't exceptions, such as throwE in an ExceptT
    """  #364 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    if TYPE_CHECKING:  #359 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]], ...]]'  #359 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]]]'  #359 (line in Coconut source)
    else:  #359 (line in Coconut source)
        _coconut_union_variants = ('ExitCaseSuccess', 'ExitCaseException', 'ExitCaseAbort')  #359 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExitCase = _coconut.class_named(_coconut_py_str('ExitCase'))(_coconut_union_ExitCase)  #359 (line in Coconut source)
if TYPE_CHECKING:  #365 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #365 (line in Coconut source)
        __match_args__ = ('x',)  #365 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #365 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.NamedTuple("ExitCaseSuccess", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #365 (line in Coconut source)
        __slots__ = ()  #365 (line in Coconut source)
class ExitCaseSuccess(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseSuccess[_coconut_typevar_A_0], _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('x',)  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        x: _coconut_typevar_A_0  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #365 (line in Coconut source)
if TYPE_CHECKING:  #366 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #366 (line in Coconut source)
        __match_args__ = ('exc',)  #366 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'ExitCaseException[_coconut.typing.Any]':  #366 (line in Coconut source)
            raise _coconut.NotImplementedError()  #366 (line in Coconut source)
        @_coconut.property  #366 (line in Coconut source)
        def exc(self) -> 'BaseException':  #366 (line in Coconut source)
            raise _coconut.NotImplementedError()  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.NamedTuple("ExitCaseException", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #366 (line in Coconut source)
        __slots__ = ()  #366 (line in Coconut source)
class ExitCaseException(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseException[_coconut_typevar_A_0], _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('exc',)  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        exc: BaseException  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #366 (line in Coconut source)
class ExitCaseAbort(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut.collections.namedtuple("ExitCaseAbort", ()), _coconut.union_variant):  #367 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ()  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)



if TYPE_CHECKING:  #359 (line in Coconut source)
    ExitCase: _coconut.typing.TypeAlias = _coconut.typing.Union[ExitCaseSuccess[_coconut_typevar_A_0], ExitCaseException[_coconut_typevar_A_0], ExitCaseAbort[_coconut_typevar_A_0]]  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    _coconut_union_ExitCase.__union_variants__ = (ExitCaseSuccess, ExitCaseException, ExitCaseAbort)  #359 (line in Coconut source)
    _coconut_union_ExitCase.__union__ = _coconut_union_ExitCase  #359 (line in Coconut source)
    ExitCase = _coconut_union_ExitCase  #359 (line in Coconut source)

if TYPE_CHECKING:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def generalBracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any, ExitCase], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #370 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #370 (line in Coconut source)

        if _coconut.isinstance(acquire, ThrowM):  #381 (line in Coconut source)
            exc = acquire.exc  #381 (line in Coconut source)
            return throwM(exc)  #381 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #382 (line in Coconut source)
        if _coconut.is_instance(acquire, _coconut_case_instance_11):  #382 (line in Coconut source)
            _coconut_case_acquire_0 = acquire  #382 (line in Coconut source)
            return Deferred(  #382 (line in Coconut source)
                _coconut_case_acquire_0, _coconut_complex_partial(generalBracket, {1: release, 2: use}, 3, ()))  #383 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #385 (line in Coconut source)
        if _coconut.is_instance(acquire, _coconut_case_instance_12):  #385 (line in Coconut source)
            _coconut_case_acquire_1 = acquire  #385 (line in Coconut source)
            return generalBracket(  #385 (line in Coconut source)
                _coconut_case_acquire_1.generalize(), release, use)  #386 (line in Coconut source)
        _coconut_case_acquire_2 = acquire  #388 (line in Coconut source)
        if (defines)(_coconut_case_acquire_2, "__generalBracket__"):  #388 (line in Coconut source)
            return method(_coconut_case_acquire_2, "__generalBracket__")(release, use)  #389 (line in Coconut source)
        _coconut_case_acquire_3 = _coconut_sentinel  #390 (line in Coconut source)
        if (isinstance)(_coconut_case_acquire_3, (IO, STM, Left, Right)) or (defines)(_coconut_case_acquire_3, "__catch__"):  #394 (line in Coconut source)
            return (asTypeOf)(mask(lambda restore: (bind)(_coconut_case_acquire_3, (lambda x:  #396 (line in Coconut source)
                (bind)(_used(restore, use, x)  #397 (line in Coconut source)
                    , (lambda exited: (bind)(release(x, exited), _coconut_partial(_finish, exited))))))), _coconut_case_acquire_3)  #398 (line in Coconut source)
        _coconut_case_acquire_4 = _coconut_sentinel  #401 (line in Coconut source)
        if (defines)(_coconut_case_acquire_4, "__controlT__"):  #401 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #402 (line in Coconut source)
                if TYPE_CHECKING:  #402 (line in Coconut source)
                    run = _coconut.typing.cast(_coconut.typing.Any, None)  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #402 (line in Coconut source)
                    except _coconut.NameError: pass  #402 (line in Coconut source)
                @_coconut_tco  #402 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #402 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)
                    if TYPE_CHECKING:  #402 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut.unmatched  #402 (line in Coconut source)
                        _coconut_match_set_name_released = _coconut.unmatched  #402 (line in Coconut source)
                        used = _coconut.unmatched  #406 (line in Coconut source)
                        released = _coconut.unmatched  #406 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #402 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #402 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #402 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_38[0]  #402 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_38[1]  #402 (line in Coconut source)
                    if _coconut_match_kwargs:  #402 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                    used = _coconut_match_set_name_used  #402 (line in Coconut source)
                    released = _coconut_match_set_name_released  #402 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #402 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((used, released))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)
                    return _coconut_tail_call_of(run)(_finish_layer(_coconut_case_acquire_4, _result(_coconut_case_acquire_4, used), used, released))  #406 (line in Coconut source)

                return _coconut_lambda_0  #402 (line in Coconut source)
            return _layer(_coconut_case_acquire_4, lambda run:  #402 (line in Coconut source)
                (bind)(  #406 (line in Coconut source)
                generalBracket(  #402 (line in Coconut source)
                run(_coconut_case_acquire_4),  #403 (line in Coconut source)
                _coconut_partial(_release_layer, _coconut_case_acquire_4, run, release),  #404 (line in Coconut source)
                lambda acquired: run((bind)(_restored(_coconut_case_acquire_4, acquired), use))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #405 (line in Coconut source)
                (lambda: (lambda: run, ))))))  #406 (line in Coconut source)
        _coconut_case_acquire_5 = _coconut_sentinel  #407 (line in Coconut source)
        return noInstance("MonadMask", _coconut_case_acquire_5)  #407 (line in Coconut source)


else:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('0 acquire, release, use', {"acquire": 'T.Any', "release": '_coconut.typing.Callable[[T.Any, ExitCase], T.Any]', "use": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #370 (line in Coconut source)
    def generalBracket(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #370 (line in Coconut source)
        while True:  #370 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #370 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #370 (line in Coconut source)
            if not _coconut_match_check_4:  #381 (line in Coconut source)
                if _coconut_match_args_len == 3:  #381 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #381 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, ThrowM):  #381 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, ThrowM, 'ThrowM', 1)  #381 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #381 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_40[0]  #381 (line in Coconut source)
                            if not _coconut_match_kwargs:  #381 (line in Coconut source)
                                _coconut_match_check_4 = True  #381 (line in Coconut source)
                if _coconut_match_check_4:  #381 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #381 (line in Coconut source)

                    return _coconut_tail_call_of(throwM)(exc)  #381 (line in Coconut source)

            if not _coconut_match_check_4:  #382 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #382 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #382 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #382 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_41, Polymorphic):  #382 (line in Coconut source)
                        _coconut_match_set_name_acquire = _coconut_match_temp_41  #382 (line in Coconut source)
                        _coconut_match_set_name_release = _coconut_match_temp_42  #382 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_43  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_4 = True  #382 (line in Coconut source)
                if _coconut_match_check_4:  #382 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #382 (line in Coconut source)
                    release = _coconut_match_set_name_release  #382 (line in Coconut source)
                    use = _coconut_match_set_name_use  #382 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(  #382 (line in Coconut source)
                        acquire, _coconut_complex_partial(generalBracket, {1: release, 2: use}, 3, ()))  #383 (line in Coconut source)

            if not _coconut_match_check_4:  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #385 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #385 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #385 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_44, Generalizable):  #385 (line in Coconut source)
                        _coconut_match_set_name_acquire = _coconut_match_temp_44  #385 (line in Coconut source)
                        _coconut_match_set_name_release = _coconut_match_temp_45  #385 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_46  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_4 = True  #385 (line in Coconut source)
                if _coconut_match_check_4:  #385 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #385 (line in Coconut source)
                    release = _coconut_match_set_name_release  #385 (line in Coconut source)
                    use = _coconut_match_set_name_use  #385 (line in Coconut source)

                    try:  #385 (line in Coconut source)
                        _coconut_tre_check_0 = generalBracket is _coconut_recursive_func_0  #385 (line in Coconut source)
                    except _coconut.NameError:  #385 (line in Coconut source)
                        _coconut_tre_check_0 = False  #385 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #385 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #385 (line in Coconut source)
                            acquire.generalize(), release, use,), {}  #386 (line in Coconut source)
                        continue  #385 (line in Coconut source)
                    else:  #385 (line in Coconut source)
                        return _coconut_tail_call_of(generalBracket)(  #385 (line in Coconut source)
                            acquire.generalize(), release, use)  #386 (line in Coconut source)


            if not _coconut_match_check_4:  #388 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #388 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #388 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #388 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_47  #388 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_48  #388 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_49  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_4 = True  #388 (line in Coconut source)
                if _coconut_match_check_4:  #388 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #388 (line in Coconut source)
                    release = _coconut_match_set_name_release  #388 (line in Coconut source)
                    use = _coconut_match_set_name_use  #388 (line in Coconut source)
                    if (defines)(acquire, "__generalBracket__"):  #388 (line in Coconut source)

                        return _coconut_tail_call_of(method(acquire, "__generalBracket__"))(release, use)  #389 (line in Coconut source)
                    else:  #388 (line in Coconut source)
                        _coconut_match_check_4 = False  #388 (line in Coconut source)

            if not _coconut_match_check_4:  #390 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #390 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #390 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #390 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_50  #390 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_51  #390 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_52  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_4 = True  #390 (line in Coconut source)
                if _coconut_match_check_4:  #390 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #390 (line in Coconut source)
                    release = _coconut_match_set_name_release  #390 (line in Coconut source)
                    use = _coconut_match_set_name_use  #390 (line in Coconut source)
                    if (isinstance)(acquire, (IO, STM, Left, Right)) or (defines)(acquire, "__catch__"):  #394 (line in Coconut source)

                        return _coconut_tail_call_of((asTypeOf))(  #400 (line in Coconut source)
                            mask(lambda restore: (bind)(acquire, (lambda x:  #396 (line in Coconut source)
                            (bind)(_used(restore, use, x)  #397 (line in Coconut source)
                                , (lambda exited: (bind)(release(x, exited), _coconut_partial(_finish, exited))))))),  #398 (line in Coconut source)
                            acquire)  #400 (line in Coconut source)
                    else:  #394 (line in Coconut source)
                        _coconut_match_check_4 = False  #390 (line in Coconut source)

            if not _coconut_match_check_4:  #401 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #401 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #401 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #401 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_53  #401 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_54  #401 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_55  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_4 = True  #401 (line in Coconut source)
                if _coconut_match_check_4:  #401 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #401 (line in Coconut source)
                    release = _coconut_match_set_name_release  #401 (line in Coconut source)
                    use = _coconut_match_set_name_use  #401 (line in Coconut source)
                    if (defines)(acquire, "__controlT__"):  #401 (line in Coconut source)

                        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #402 (line in Coconut source)
                            if TYPE_CHECKING:  #402 (line in Coconut source)
                                run = _coconut.typing.cast(_coconut.typing.Any, None)  #402 (line in Coconut source)
                            else:  #402 (line in Coconut source)
                                try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #402 (line in Coconut source)
                                except _coconut.NameError: pass  #402 (line in Coconut source)
                            @_coconut_tco  #402 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #402 (line in Coconut source)
                            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)
                                if TYPE_CHECKING:  #402 (line in Coconut source)
                                    _coconut_match_set_name_used = _coconut.unmatched  #402 (line in Coconut source)
                                    _coconut_match_set_name_released = _coconut.unmatched  #402 (line in Coconut source)
                                    used = _coconut.unmatched  #406 (line in Coconut source)
                                    released = _coconut.unmatched  #406 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
                                if not (_coconut_match_args_len == 1):  #402 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_args[0]  #402 (line in Coconut source)
                                if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #402 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                                _coconut_match_set_name_used = _coconut_match_temp_38[0]  #402 (line in Coconut source)
                                _coconut_match_set_name_released = _coconut_match_temp_38[1]  #402 (line in Coconut source)
                                if _coconut_match_kwargs:  #402 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def ((used, released))', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)
                                used = _coconut_match_set_name_used  #402 (line in Coconut source)
                                released = _coconut_match_set_name_released  #402 (line in Coconut source)
                                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #402 (line in Coconut source)
                                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((used, released))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)
                                return _coconut_tail_call_of(run)(_finish_layer(acquire, _result(acquire, used), used, released))  #406 (line in Coconut source)

                            return _coconut_lambda_0  #402 (line in Coconut source)
                        return _coconut_tail_call_of(_layer)(acquire, lambda run:  #402 (line in Coconut source)
                            (bind)(  #406 (line in Coconut source)
                            generalBracket(  #402 (line in Coconut source)
                            run(acquire),  #403 (line in Coconut source)
                            _coconut_partial(_release_layer, acquire, run, release),  #404 (line in Coconut source)
                            lambda acquired: run((bind)(_restored(acquire, acquired), use))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #405 (line in Coconut source)
                            (lambda: (lambda: run, ))))))  #406 (line in Coconut source)
                    else:  #401 (line in Coconut source)
                        _coconut_match_check_4 = False  #401 (line in Coconut source)

            if not _coconut_match_check_4:  #407 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #407 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acquire" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_args[0]  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_4 = True  #407 (line in Coconut source)
                if _coconut_match_check_4:  #407 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #407 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadMask", acquire)  #407 (line in Coconut source)



            if _coconut_match_check_4 is False:  #370 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def generalBracket', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)
            return None  #370 (line in Coconut source)

    _coconut_recursive_func_0 = generalBracket  #370 (line in Coconut source)



@_coconut_tco  #410 (line in Coconut source)
def _used(restore: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #410 (line in Coconut source)
    """How using a resource ended, which can also be when use itself is called."""  #411 (line in Coconut source)
    try:  #412 (line in Coconut source)
        m = use(x)  #413 (line in Coconut source)
    except BaseException as err:  #414 (line in Coconut source)
        return _coconut_tail_call_of(pure)(ExitCaseException(err))  #415 (line in Coconut source)
    return _coconut_tail_call_of(_exited)(restore(m))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_used)  #410 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _exited(m: T.Any) -> T.Any:  #419 (line in Coconut source)
    """Runs m, returning how it ended instead of throwing."""  #420 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(fmap(ExitCaseSuccess, m), _coconut_base_compose(ExitCaseException, (pure, 0, False)))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exited)  #419 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def _finish(exited: ExitCase, released: T.Any) -> T.Any:  #424 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #424 (line in Coconut source)
            if _coconut.isinstance(exited, ExitCaseSuccess) or _coconut.isinstance(exited, ExitCaseException) or _coconut.isinstance(exited, ExitCaseAbort):  #424 (line in Coconut source)
                pass  #424 (line in Coconut source)
            else:  #424 (line in Coconut source)
                _coconut.match_must_be_total(exited)  #424 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess):  #426 (line in Coconut source)
            x = exited.x  #426 (line in Coconut source)
            return pure((x, released))  #426 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseException):  #427 (line in Coconut source)
            exc = exited.exc  #427 (line in Coconut source)
            return throwM(exc)  #427 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseAbort):  #428 (line in Coconut source)
            return noInstance("MonadMask", released)  #428 (line in Coconut source)


        # In a transformer, the inner monad's bracket sees the layer's states (what
        #  run returns), where a use that succeeded there could still have failed in
        #  this layer. The states thread through acquire, use, and release in turn.


        raise _coconut.NotImplementedError  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 exited, released', {"exited": 'ExitCase', "released": 'T.Any', "return": 'T.Any'})  #424 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #424 (line in Coconut source)
        if not _coconut_match_check_5:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, ExitCaseSuccess):  #426 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #426 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_57  #426 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #426 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58[0]  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_5 = True  #426 (line in Coconut source)
            if _coconut_match_check_5:  #426 (line in Coconut source)
                x = _coconut_match_set_name_x  #426 (line in Coconut source)
                released = _coconut_match_set_name_released  #426 (line in Coconut source)

                return _coconut_tail_call_of(pure)((x, released))  #426 (line in Coconut source)

        if not _coconut_match_check_5:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2:  #427 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, ExitCaseException):  #427 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is ExitCaseException and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, ExitCaseException, 'ExitCaseException', 1)  #427 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_60[0]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_5 = True  #427 (line in Coconut source)
            if _coconut_match_check_5:  #427 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #427 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #427 (line in Coconut source)

        if not _coconut_match_check_5:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #428 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, ExitCaseAbort):  #428 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is ExitCaseAbort and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, ExitCaseAbort, 'ExitCaseAbort', 0)  #428 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_62  #428 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_5 = True  #428 (line in Coconut source)
            if _coconut_match_check_5:  #428 (line in Coconut source)
                released = _coconut_match_set_name_released  #428 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", released)  #428 (line in Coconut source)








        if _coconut_match_check_5 is False:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)




if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _release_layer(t: T.Any, run: T.Any, release: T.Any, acquired: T.Any, exited: ExitCase) -> T.Any:  #436 (line in Coconut source)

        _coconut_case_t_0 = t  #444 (line in Coconut source)
        _coconut_case_acquired_0 = acquired  #444 (line in Coconut source)
        if not _result(_coconut_case_t_0, _coconut_case_acquired_0):  #444 (line in Coconut source)
            return pure(_coconut_case_acquired_0)  #444 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess):  #445 (line in Coconut source)
            _coconut_case_t_1 = t  #445 (line in Coconut source)
            _coconut_case_run_0 = run  #445 (line in Coconut source)
            _coconut_case_release_0 = release  #445 (line in Coconut source)
            _coconut_case_acquired_1 = acquired  #445 (line in Coconut source)
            used = exited.x  #445 (line in Coconut source)
            if _result(_coconut_case_t_1, used):  #445 (line in Coconut source)
                return _coconut_case_run_0((bind)(  #446 (line in Coconut source)
                    _restored(_coconut_case_t_1, used),  #447 (line in Coconut source)
                    (lambda x: _coconut_case_release_0(_got(_coconut_case_t_1, _coconut_case_acquired_1), ExitCaseSuccess(x)))))  #448 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess):  #450 (line in Coconut source)
            return run((bind)(_restored(t, acquired), (lambda x: release(x, ExitCaseAbort()))))  #451 (line in Coconut source)
        return run(  #452 (line in Coconut source)
            (bind)  #453 (line in Coconut source)
            (  #452 (line in Coconut source)
            _restored(t, acquired), (lambda x: release(x, exited))))  #453 (line in Coconut source)


else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('0 t, run, release, acquired, exited', {"t": 'T.Any', "run": 'T.Any', "release": 'T.Any', "acquired": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #436 (line in Coconut source)
    def _release_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        if not _coconut_match_check_6:  #444 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #444 (line in Coconut source)
                if not _coconut_match_kwargs:  #444 (line in Coconut source)
                    _coconut_match_check_6 = True  #444 (line in Coconut source)
            if _coconut_match_check_6:  #444 (line in Coconut source)
                t = _coconut_match_set_name_t  #444 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #444 (line in Coconut source)
                if not _result(t, acquired):  #444 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(acquired)  #444 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_6 = False  #444 (line in Coconut source)

        if not _coconut_match_check_6:  #445 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #445 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #445 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #445 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #445 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #445 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[4]  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, ExitCaseSuccess):  #445 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #445 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #445 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut_match_temp_65[0]  #445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #445 (line in Coconut source)
                            _coconut_match_check_6 = True  #445 (line in Coconut source)
            if _coconut_match_check_6:  #445 (line in Coconut source)
                t = _coconut_match_set_name_t  #445 (line in Coconut source)
                run = _coconut_match_set_name_run  #445 (line in Coconut source)
                release = _coconut_match_set_name_release  #445 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #445 (line in Coconut source)
                used = _coconut_match_set_name_used  #445 (line in Coconut source)
                if _result(t, used):  #445 (line in Coconut source)

                    return _coconut_tail_call_of(run)(  #446 (line in Coconut source)
                        (bind)  #448 (line in Coconut source)
                        (  #446 (line in Coconut source)
                        _restored(t, used),  #447 (line in Coconut source)
                        (lambda x: release(_got(t, acquired), ExitCaseSuccess(x)))))  #448 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut_match_check_6 = False  #445 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #450 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #450 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #450 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #450 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #450 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[4]  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, ExitCaseSuccess):  #450 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #450 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)
                t = _coconut_match_set_name_t  #450 (line in Coconut source)
                run = _coconut_match_set_name_run  #450 (line in Coconut source)
                release = _coconut_match_set_name_release  #450 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #450 (line in Coconut source)

                return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, ExitCaseAbort()))))  #451 (line in Coconut source)

        if not _coconut_match_check_6:  #452 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("acquired" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("exited" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #452 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("run")  #452 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("release")  #452 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("acquired")  #452 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("exited")  #452 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_68  #452 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_69  #452 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_70  #452 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_temp_71  #452 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_match_temp_72  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_6 = True  #452 (line in Coconut source)
            if _coconut_match_check_6:  #452 (line in Coconut source)
                t = _coconut_match_set_name_t  #452 (line in Coconut source)
                run = _coconut_match_set_name_run  #452 (line in Coconut source)
                release = _coconut_match_set_name_release  #452 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #452 (line in Coconut source)
                exited = _coconut_match_set_name_exited  #452 (line in Coconut source)

                return _coconut_tail_call_of(run)(  #452 (line in Coconut source)
                    (bind)  #453 (line in Coconut source)
                    (  #452 (line in Coconut source)
                    _restored(t, acquired), (lambda x: release(x, exited))))  #453 (line in Coconut source)



        if _coconut_match_check_6 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_layer', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




@_coconut_tco  #457 (line in Coconut source)
def _got(t: T.Any, state: T.Any) -> T.Any:  #457 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_result(t, state))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_got)  #457 (line in Coconut source)


if TYPE_CHECKING:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def _finish_layer(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> T.Any:  #460 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #460 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #460 (line in Coconut source)
                pass  #460 (line in Coconut source)
            else:  #460 (line in Coconut source)
                _coconut.match_must_be_total(result)  #460 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #463 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #462 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #462 (line in Coconut source)
            return fmap(lambda y: (x, y), _restored(t, released))  #462 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #463 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_13):  #463 (line in Coconut source)
            return (bind)(_restored(t, released),  #463 (line in Coconut source)
                (lambda _: _restored(t, used)))  #464 (line in Coconut source)


        raise _coconut.NotImplementedError  #460 (line in Coconut source)
else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params('2 t, result, used, released', {"t": 'T.Any', "result": 'Maybe[T.Any]', "used": 'T.Any', "released": 'T.Any', "return": 'T.Any'})  #460 (line in Coconut source)
    def _finish_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_7:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #462 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #462 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #462 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_74  #462 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75[0]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_7 = True  #462 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #462 (line in Coconut source)
                        _coconut_match_check_7 = None  #462 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_73, Just, 'Just', 1, ())  #462 (line in Coconut source)
            if _coconut_match_check_7:  #462 (line in Coconut source)
                t = _coconut_match_set_name_t  #462 (line in Coconut source)
                x = _coconut_match_set_name_x  #462 (line in Coconut source)
                released = _coconut_match_set_name_released  #462 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(lambda y: (x, y), _restored(t, released))  #462 (line in Coconut source)

        if not _coconut_match_check_7:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #463 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #463 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #463 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #463 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #463 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_76, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #463 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_77  #463 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_78  #463 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #463 (line in Coconut source)
                        if not _coconut_match_kwargs:  #463 (line in Coconut source)
                            _coconut_match_check_7 = True  #463 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #463 (line in Coconut source)
                        _coconut_match_check_7 = None  #463 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_76, Nothing, 'Nothing', 0, ())  #463 (line in Coconut source)
            if _coconut_match_check_7:  #463 (line in Coconut source)
                t = _coconut_match_set_name_t  #463 (line in Coconut source)
                used = _coconut_match_set_name_used  #463 (line in Coconut source)
                released = _coconut_match_set_name_released  #463 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_restored(t, released),  #463 (line in Coconut source)
                    (lambda _: _restored(t, used)))  #464 (line in Coconut source)



        if not _coconut_match_check_7:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish_layer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_2)  #460 (line in Coconut source)




@_coconut_tco  #468 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #468 (line in Coconut source)
    """
    bracket :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- releases what it acquires however the use ends
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, _: release(x), use))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #468 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #476 (line in Coconut source)
    """
    bracket_ :: MonadMask m => m a -> m c -> m b -> m b
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def finally_(m: T.Any, finalizer: T.Any) -> T.Any:  #483 (line in Coconut source)
    """
    finally :: MonadMask m => m a -> m b -> m a
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(  #487 (line in Coconut source)
        pure(()), finalizer, m if (defines)(m, "__bind__") else noInstance("MonadMask", m))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #483 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def bracketOnError(  #492 (line in Coconut source)
    acquire: T.Any,  #493 (line in Coconut source)
    release: _coconut.typing.Callable[[T.Any], T.Any],  #494 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], T.Any]  #495 (line in Coconut source)
    ) -> T.Any:  #496 (line in Coconut source)
    """
    bracketOnError :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- like bracket, but only releases if the use fails in some way
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(  #501 (line in Coconut source)
        acquire,  #502 (line in Coconut source)
        lambda x, exited: pure(()) if (_coconut.isinstance)(exited, ExitCaseSuccess) else release(x),  #503 (line in Coconut source)
        use))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #492 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #508 (line in Coconut source)
    """
    onError :: MonadMask m => m a -> m b -> m a
    -- runs handler if m fails in any way (onException ignores failures that
    --  aren't exceptions, such as throwE in an ExceptT)
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(pure(()), lambda _: handler, lambda _: m)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #508 (line in Coconut source)


__all__ = [  #517 (line in Coconut source)
    "MonadThrow",  #518 (line in Coconut source)
    "throwM",  #519 (line in Coconut source)
    "MonadCatch",  #520 (line in Coconut source)
    "catch",  #521 (line in Coconut source)
    "handle",  #522 (line in Coconut source)
    "catchAll",  #523 (line in Coconut source)
    "handleAll",  #524 (line in Coconut source)
    "catchIOError",  #525 (line in Coconut source)
    "handleIOError",  #526 (line in Coconut source)
    "catchJust",  #527 (line in Coconut source)
    "handleJust",  #528 (line in Coconut source)
    "catchIf",  #529 (line in Coconut source)
    "handleIf",  #530 (line in Coconut source)
    "try_",  #531 (line in Coconut source)
    "tryJust",  #532 (line in Coconut source)
    "Handler",  #533 (line in Coconut source)
    "catches",  #534 (line in Coconut source)
    "onException",  #535 (line in Coconut source)
    "MonadMask",  #536 (line in Coconut source)
    "mask",  #537 (line in Coconut source)
    "mask_",  #538 (line in Coconut source)
    "uninterruptibleMask",  #539 (line in Coconut source)
    "uninterruptibleMask_",  #540 (line in Coconut source)
    "ExitCase",  #541 (line in Coconut source)
    "ExitCaseSuccess",  #542 (line in Coconut source)
    "ExitCaseException",  #543 (line in Coconut source)
    "ExitCaseAbort",  #544 (line in Coconut source)
    "generalBracket",  #545 (line in Coconut source)
    "bracket",  #546 (line in Coconut source)
    "bracket_",  #547 (line in Coconut source)
    "finally_",  #548 (line in Coconut source)
    "bracketOnError",  #549 (line in Coconut source)
    "onError",  #550 (line in Coconut source)
    "SomeException",  #551 (line in Coconut source)
    "IOError",  #552 (line in Coconut source)
    "toException",  #553 (line in Coconut source)
    "fromException",  #554 (line in Coconut source)
    "displayException"]  #555 (line in Coconut source)
