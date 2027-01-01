#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fb83acc

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer.Class: the MonadWriter class (as in Haskell's mtl),
whose writer, tell, listen, listens, pass_, and censor work in any monad
with an output: Writer, WriterT, RWST, and any other monad transformer over
one of those (tell is lifted into it automatically, and listen and pass_
reach the inner output).

Instances: a static __writer__(aw) method, where aw is a (result, output)
pair, and __listen__(self) and __pass__(self) methods. The ones
that a transformer doesn't have are lifted to its inner monad (see
Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import Generalizable  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import Deferred  #17 (line in Coconut source)
from prelude.base.classes import DeferredBind  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #26 (line in Coconut source)


class MonadWriter(T.Protocol):  #29 (line in Coconut source)
    """
    class (Monoid w, Monad m) => MonadWriter w m | m -> w where
        writer :: (a, w) -> m a
        listen :: m a -> m (a, w)
        pass :: m (a, w -> w) -> m a
    """  #35 (line in Coconut source)
    @staticmethod  #36 (line in Coconut source)
    def __writer__(aw: T.Any, /) -> T.Any:  #37 (line in Coconut source)
        ...  #37 (line in Coconut source)


    def __listen__(self) -> T.Any:  #39 (line in Coconut source)
        ...  #39 (line in Coconut source)


    def __pass__(self) -> T.Any:  #41 (line in Coconut source)
        ...  #41 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #41 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

class WriterOp(_coconut.collections.namedtuple("WriterOp", ('aw',)), Polymorphic):  #44 (line in Coconut source)
    """
    writer(aw) before it knows what MonadWriter it's in; resolved using the
    __writer__ method, or lifted with __lift__ (see asTypeOf)
    """  #48 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('aw',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (aw,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #44 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #44 (line in Coconut source)
        __iter_getitem__ = None  #44 (line in Coconut source)

    if TYPE_CHECKING:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #50 (line in Coconut source)

            _coconut_case_example_0 = example  #52 (line in Coconut source)
            if (defines)(_coconut_case_example_0, "__writer__"):  #55 (line in Coconut source)
                return method(_coconut_case_example_0, "__writer__")(self.aw)  #56 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #57 (line in Coconut source)
            if (defines)(_coconut_case_example_1, "__lift__"):  #60 (line in Coconut source)
                return method(_coconut_case_example_1, "__lift__")(self)  #61 (line in Coconut source)
            _coconut_case_example_2 = _coconut_sentinel  #62 (line in Coconut source)
            raise TypeError(f"no MonadWriter instance for {type(_coconut_case_example_2).__name__}")  #63 (line in Coconut source)

    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #50 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #52 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #52 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    self = _coconut_match_set_name_self  #52 (line in Coconut source)
                    example = _coconut_match_set_name_example  #52 (line in Coconut source)
                    if (defines)(example, "__writer__"):  #55 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__writer__"))(self.aw)  #56 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        _coconut_match_check_0 = False  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #57 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #57 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    self = _coconut_match_set_name_self  #57 (line in Coconut source)
                    example = _coconut_match_set_name_example  #57 (line in Coconut source)
                    if (defines)(example, "__lift__"):  #60 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #61 (line in Coconut source)
                    else:  #60 (line in Coconut source)
                        _coconut_match_check_0 = False  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #62 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    example = _coconut_match_set_name_example  #62 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(example).__name__}")  #63 (line in Coconut source)


            if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




    @_coconut_tco  #65 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #67 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<writer>"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('aw',))  #69 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #72 (line in Coconut source)
    """
    writer :: MonadWriter w m => (a, w) -> m a
    """  #75 (line in Coconut source)
    return WriterOp(aw)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def tell(w: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    tell :: MonadWriter w m => w -> m ()
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(writer)(((), w))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #79 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #86 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #86 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #93 (line in Coconut source)
            a = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(m))[0]  #93 (line in Coconut source)
            return Pure((a, mempty))  #93 (line in Coconut source)
        if _coconut.isinstance(m, WriterOp) and _coconut.isinstance(m.aw, _coconut.abc.Sequence) and not _coconut.isinstance(m.aw, (_coconut.str, _coconut.bytes)) and _coconut.len(m.aw) == 2 and _coconut.bool():  #94 (line in Coconut source)
            x = m.aw[0]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            out = m.aw[1]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            return WriterOp(((x, out), out))  #94 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #95 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #95 (line in Coconut source)
            return Deferred(_coconut_case_m_0, listen)  #95 (line in Coconut source)
        _coconut_case_m_1 = _coconut_sentinel  #96 (line in Coconut source)
        if (defines)(_coconut_case_m_1, "__listen__"):  #96 (line in Coconut source)
            return method(_coconut_case_m_1, "__listen__")()  #96 (line in Coconut source)
        _coconut_case_m_2 = _coconut_sentinel  #97 (line in Coconut source)
        if (defines)(_coconut_case_m_2, "__controlT__"):  #97 (line in Coconut source)
            return _lift_listen(_coconut_case_m_2, listen, _coconut_case_m_2)  #97 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #98 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #98 (line in Coconut source)
            return listen(_coconut_case_m_3.generalize())  #98 (line in Coconut source)
        _coconut_case_m_4 = _coconut_sentinel  #99 (line in Coconut source)
        raise TypeError(f"no MonadWriter instance for {type(_coconut_case_m_4).__name__}")  #100 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #86 (line in Coconut source)
    def listen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #86 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #86 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #86 (line in Coconut source)
        while True:  #86 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
            if not _coconut_match_check_1:  #93 (line in Coconut source)
                if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #93 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_1 = True  #93 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #93 (line in Coconut source)
                            _coconut_match_check_1 = None  #93 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Pure, 'Pure', 1, ())  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    a = _coconut_match_set_name_a  #93 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)((a, mempty))  #93 (line in Coconut source)

            if not _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, WriterOp):  #94 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, WriterOp, 'WriterOp', 1)  #94 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #94 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #94 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #94 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_match_temp_9[1]  #94 (line in Coconut source)
                                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                    _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    out = _coconut_match_set_name_out  #94 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(WriterOp((x, out)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                    return WriterOp(((x, out), out))  #94 (line in Coconut source)

            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Polymorphic):  #95 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_10  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, listen)  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #96 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)
                    if (defines)(m, "__listen__"):  #96 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__listen__"))()  #96 (line in Coconut source)
                    else:  #96 (line in Coconut source)
                        _coconut_match_check_1 = False  #96 (line in Coconut source)

            if not _coconut_match_check_1:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #97 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    m = _coconut_match_set_name_m  #97 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_listen)(m, listen, m)  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_1 = False  #97 (line in Coconut source)

            if not _coconut_match_check_1:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #98 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Generalizable):  #98 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_match_check_1:  #98 (line in Coconut source)
                    m = _coconut_match_set_name_m  #98 (line in Coconut source)

                    try:  #98 (line in Coconut source)
                        _coconut_tre_check_0 = listen is _coconut_recursive_func_0  #98 (line in Coconut source)
                    except _coconut.NameError:  #98 (line in Coconut source)
                        _coconut_tre_check_0 = False  #98 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #98 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m.generalize())  #98 (line in Coconut source)
                        continue  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        return _coconut_tail_call_of(listen)(m.generalize())  #98 (line in Coconut source)


            if not _coconut_match_check_1:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #99 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_14  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    m = _coconut_match_set_name_m  #99 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(m).__name__}")  #100 (line in Coconut source)



            if not _coconut_match_check_1:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def listen', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #86 (line in Coconut source)
            return None  #86 (line in Coconut source)

    _coconut_recursive_func_0 = listen  #86 (line in Coconut source)



if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #103 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #103 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut.isinstance(m, Pure) and _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(m))[0]  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #110 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #110 (line in Coconut source)
            a = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return Pure(a)  #110 (line in Coconut source)
        if _coconut.isinstance(m, WriterOp) and _coconut.isinstance(m.aw, _coconut.abc.Sequence) and not _coconut.isinstance(m.aw, (_coconut.str, _coconut.bytes)) and _coconut.len(m.aw) == 2 and _coconut.bool():  #111 (line in Coconut source)
            _coconut_case_item_1 = m.aw[0]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #111 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #111 (line in Coconut source)
            x = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            func = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            out = m.aw[1]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            return WriterOp((x, func(out)))  #111 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #112 (line in Coconut source)
            _coconut_case_m_5 = m  #112 (line in Coconut source)
            return Deferred(_coconut_case_m_5, pass_)  #112 (line in Coconut source)
        _coconut_case_m_6 = _coconut_sentinel  #113 (line in Coconut source)
        if (defines)(_coconut_case_m_6, "__pass__"):  #113 (line in Coconut source)
            return method(_coconut_case_m_6, "__pass__")()  #113 (line in Coconut source)
        _coconut_case_m_7 = _coconut_sentinel  #114 (line in Coconut source)
        if (defines)(_coconut_case_m_7, "__controlT__"):  #114 (line in Coconut source)
            return _lift_pass(_coconut_case_m_7, pass_, _coconut_case_m_7)  #114 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #115 (line in Coconut source)
            _coconut_case_m_8 = _coconut_sentinel  #115 (line in Coconut source)
            return pass_(_coconut_case_m_8.generalize())  #115 (line in Coconut source)
        _coconut_case_m_9 = _coconut_sentinel  #116 (line in Coconut source)
        raise TypeError(f"no MonadWriter instance for {type(_coconut_case_m_9).__name__}")  #117 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #103 (line in Coconut source)
    def pass_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #103 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #103 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #103 (line in Coconut source)
        while True:  #103 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
            if not _coconut_match_check_2:  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #110 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #110 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #110 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #110 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_17[0]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_2 = True  #110 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #110 (line in Coconut source)
                            _coconut_match_check_2 = None  #110 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, Pure, 'Pure', 1, ())  #110 (line in Coconut source)
                if _coconut_match_check_2:  #110 (line in Coconut source)
                    a = _coconut_match_set_name_a  #110 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #110 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pure((a, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)(a)  #110 (line in Coconut source)

            if not _coconut_match_check_2:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, WriterOp):  #111 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, WriterOp, 'WriterOp', 1)  #111 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #111 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #111 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #111 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_20[0]  #111 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_match_temp_20[1]  #111 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #111 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #111 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_21[1]  #111 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                        _coconut_match_check_2 = True  #111 (line in Coconut source)
                if _coconut_match_check_2:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
                    func = _coconut_match_set_name_func  #111 (line in Coconut source)
                    out = _coconut_match_set_name_out  #111 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #111 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(WriterOp(((x, func), out)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)

                    return WriterOp((x, func(out)))  #111 (line in Coconut source)

            if not _coconut_match_check_2:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #112 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, Polymorphic):  #112 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_22  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
                if _coconut_match_check_2:  #112 (line in Coconut source)
                    m = _coconut_match_set_name_m  #112 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, pass_)  #112 (line in Coconut source)

            if not _coconut_match_check_2:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #113 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_23  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_match_check_2:  #113 (line in Coconut source)
                    m = _coconut_match_set_name_m  #113 (line in Coconut source)
                    if (defines)(m, "__pass__"):  #113 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__pass__"))()  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        _coconut_match_check_2 = False  #113 (line in Coconut source)

            if not _coconut_match_check_2:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #114 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_2 = True  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    m = _coconut_match_set_name_m  #114 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #114 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_pass)(m, pass_, m)  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_check_2 = False  #114 (line in Coconut source)

            if not _coconut_match_check_2:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #115 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Generalizable):  #115 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_25  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_match_check_2:  #115 (line in Coconut source)
                    m = _coconut_match_set_name_m  #115 (line in Coconut source)

                    try:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = pass_ is _coconut_recursive_func_1  #115 (line in Coconut source)
                    except _coconut.NameError:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = False  #115 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #115 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(m.generalize())  #115 (line in Coconut source)
                        continue  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        return _coconut_tail_call_of(pass_)(m.generalize())  #115 (line in Coconut source)


            if not _coconut_match_check_2:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #116 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_26  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    m = _coconut_match_set_name_m  #116 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(m).__name__}")  #117 (line in Coconut source)



            if not _coconut_match_check_2:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def pass_', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #103 (line in Coconut source)
            return None  #103 (line in Coconut source)

    _coconut_recursive_func_1 = pass_  #103 (line in Coconut source)



@_coconut_tco  #120 (line in Coconut source)
def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #123 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #124 (line in Coconut source)
    else:  #124 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #124 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #124 (line in Coconut source)
                a = _coconut_sentinel  #124 (line in Coconut source)
                w = _coconut_sentinel  #124 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[0]  #124 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2)):  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_27[0]  #124 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_27[1]  #124 (line in Coconut source)
            if _coconut_match_kwargs:  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
            a = _coconut_match_set_name_a  #124 (line in Coconut source)
            w = _coconut_match_set_name_w  #124 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #124 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
            return (a, func(w))  #124 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(m))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(pass_)(fmap(lambda a: (a, func), m))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #127 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "WriterOp",  #135 (line in Coconut source)
    "writer",  #136 (line in Coconut source)
    "tell",  #137 (line in Coconut source)
    "listen",  #138 (line in Coconut source)
    "pass_",  #139 (line in Coconut source)
    "listens",  #140 (line in Coconut source)
    "censor",  #141 (line in Coconut source)
    "MonadWriter"]  #142 (line in Coconut source)
