#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26f471da

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Writer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Writer (the HaTeX package): a monad that writes LaTeX, so
that do notation can put it together.

    @do
    async def body() -> LaTeXT[IO, Unit]:
        await section("Hello")
        await fromLaTeX("It's ")
        now = await liftIO(getCurrentTime)
        return textell(texttt(show(now)))

What the functions of this package give is LaTeX, which await writes, in a
LaTeXT or any transformer over one; given an action, as in document(body()),
they give an action.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.builder import Rope  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import lift  #20 (line in Coconut source)
from prelude.base.classes import Mempty  #20 (line in Coconut source)
from prelude.base.classes import Pure  #20 (line in Coconut source)
from prelude.base.classes import asActionOf  #20 (line in Coconut source)
from prelude.base.classes import liftA2  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.foldable import traverse  #30 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #33 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #34 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #34 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeXC  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #42 (line in Coconut source)
from prelude.Text.LaTeX.Base.Warnings import Warning  #43 (line in Coconut source)
from prelude.Text.LaTeX.Base.Warnings import check  #43 (line in Coconut source)
from prelude.Text.LaTeX.Base.Warnings import checkAll  #43 (line in Coconut source)


class _Pieces(Rope):  #46 (line in Coconut source)
    """LaTeX that's put together when all of it has been written."""  #47 (line in Coconut source)
    _empty = TeXEmpty()  #48 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def build(self) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(joined)(self.chunks())  #50 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #50 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_LaTeXT(_coconut.typing.Tuple['WriterT[_Pieces, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #53 (line in Coconut source)
        __match_args__ = ('unwrapLaTeXT',)  #53 (line in Coconut source)
        def __new__(cls, unwrapLaTeXT: 'WriterT[_Pieces, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def unwrapLaTeXT(self) -> 'WriterT[_Pieces, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_LaTeXT(_coconut.NamedTuple("LaTeXT", [("unwrapLaTeXT", 'WriterT[_Pieces, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class LaTeXT(_coconut_data_fields_LaTeXT[_coconut_typevar_M_0, _coconut_typevar_A_0], LaTeXC, TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #53 (line in Coconut source)
    """
    newtype LaTeXT m a = LaTeXT {unwrapLaTeXT :: WriterT LaTeX m a}
    -- an action of the monad m that writes LaTeX too: a MonadTrans, MonadIO,
    --  and LaTeXC, and a Monoid if its result is one
    """  #58 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('unwrapLaTeXT',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        unwrapLaTeXT: WriterT[_Pieces, _coconut_typevar_M_0, _coconut_typevar_A_0]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapLaTeXT,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #53 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #53 (line in Coconut source)
        __iter_getitem__ = None  #53 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __fromLaTeX__(l: LaTeX) -> LaTeXT[T.Any, Unit]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(textell)(l)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __fromString__(s: str) -> LaTeXT[T.Any, Unit]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(textell)(s)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __liftListL__(  #66 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut.typing.Sequence[LaTeX]], LaTeX],  #67 (line in Coconut source)
        ls: _coconut.typing.Sequence[T.Any]  #68 (line in Coconut source)
        ) -> LaTeXT[T.Any, Unit]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(traverse(extractLaTeX_, ls).__bind__)(_coconut_base_compose(func, (textell, 0, False)))  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> LaTeXT[_coconut_typevar_M_0, T.Any]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #71 (line in Coconut source)
            mappend, self, asLaTeXT(other))  #72 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __mempty__() -> LaTeXT[T.Any, Unit]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(textell)(TeXEmpty())  #76 (line in Coconut source)


    def __repr__(self) -> str:  #78 (line in Coconut source)
        """What's written, if that doesn't need another monad's effects."""  #79 (line in Coconut source)
        _coconut_case_match_to_0 = self.unwrapLaTeXT.action  #80 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #81 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            return f"<LaTeXT {execLaTeXM(self)!r}>"  #81 (line in Coconut source)
        return "<LaTeXT>"  #82 (line in Coconut source)


    #: type LaTeXT_ m = LaTeXT m ()

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapLaTeXT',))  #82 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    LaTeXT_ = _coconut.TypeAliasType("LaTeXT_", 'LaTeXT[_coconut_typevar_M_1, Unit]', type_params=(_coconut_typevar_M_1,))  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    LaTeXT_ = _coconut_type_alias('LaTeXT_', 'LaTeXT[_coconut_typevar_M_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_M_1,))  #86 (line in Coconut source)


#: type LaTeXM = LaTeXT Identity
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #89 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    LaTeXM = _coconut.TypeAliasType("LaTeXM", 'LaTeXT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    LaTeXM = _coconut_type_alias('LaTeXM', 'LaTeXT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #89 (line in Coconut source)



@_coconut_tco  #92 (line in Coconut source)
def asLaTeXT(m: T.Any) -> LaTeXT[T.Any, T.Any]:  #92 (line in Coconut source)
    """
    asLaTeXT :: LaTeXT m a -> LaTeXT m a
    -- turns LaTeX, strs, and placeholders like pure(x) and lift(m) into LaTeXTs
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(T.cast(T.Any, toLaTeXC(m)), _null)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLaTeXT)  #92 (line in Coconut source)


_null: LaTeXT[T.Any, T.Any] = LaTeXT(WriterT(pure((None, _Pieces(TeXEmpty())))))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _written(w: T.Any) -> LaTeX:  #103 (line in Coconut source)
        """Everything that a LaTeXT wrote."""  #103 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(w, _coconut_case_instance_0):  #106 (line in Coconut source)
            return TeXEmpty()  #106 (line in Coconut source)
        return w.build()  #107 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'LaTeX'})  #103 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """Everything that a LaTeXT wrote."""  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #106 (line in Coconut source)
                        _coconut_match_check_0 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Mempty, 'Mempty', 0, ())  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return _coconut_tail_call_of(TeXEmpty)()  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #107 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                w = _coconut_match_set_name_w  #107 (line in Coconut source)

                return _coconut_tail_call_of(w.build)()  #107 (line in Coconut source)



        if not _coconut_match_check_0:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




@_coconut_tco  #110 (line in Coconut source)
def runLaTeXT(m: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    runLaTeXT :: LaTeXT m a -> m (a, LaTeX)
    """  #113 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, _written(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #114 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #114 (line in Coconut source)
                a = _coconut.unmatched  #114 (line in Coconut source)
                w = _coconut.unmatched  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #114 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_4[0]  #114 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_4[1]  #114 (line in Coconut source)
            if _coconut_match_kwargs:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            a = _coconut_match_set_name_a  #114 (line in Coconut source)
            w = _coconut_match_set_name_w  #114 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
            return (a, _written(w))  #114 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, _written(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), runWriterT(asLaTeXT(m).unwrapLaTeXT))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLaTeXT)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def execLaTeXT(m: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    execLaTeXT :: Monad m => LaTeXT m a -> m LaTeX
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runLaTeXT(m))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execLaTeXT)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def runLaTeXM(m: T.Any) -> (_coconut.typing.Tuple[T.Any, LaTeX]):  #124 (line in Coconut source)
    """
    runLaTeXM :: LaTeXM a -> (a, LaTeX)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runLaTeXT(m))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLaTeXM)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def execLaTeXM(m: T.Any) -> LaTeX:  #131 (line in Coconut source)
    """
    execLaTeXM :: LaTeXM a -> LaTeX
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(execLaTeXT(m))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execLaTeXM)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def execLaTeXTWarn(m: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    execLaTeXTWarn :: Monad m => LaTeXT m a -> m (LaTeX, [Warning])
    -- with what might be wrong in it
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_with_warnings, execLaTeXT(m))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execLaTeXTWarn)  #138 (line in Coconut source)


def _with_warnings(l: LaTeX) -> (_coconut.typing.Tuple[LaTeX, _coconut.typing.Sequence[Warning]]):  #146 (line in Coconut source)
    return (l, check(checkAll, l))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_warnings)  #146 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def extractLaTeX(m: LaTeXT[_coconut_typevar_M_2, _coconut_typevar_A_2]) -> LaTeXT[_coconut_typevar_M_2, (_coconut.typing.Tuple[_coconut_typevar_A_2, LaTeX])]:  #149 (line in Coconut source)
    """
    extractLaTeX :: Monad m => LaTeXT m a -> LaTeXT m (a, LaTeX)
    -- runs an action, and gives what it would have written
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(lift(runLaTeXT(m)), _null)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractLaTeX)  #149 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def extractLaTeX_(m: LaTeXT[_coconut_typevar_M_3, T.Any]) -> LaTeXT[_coconut_typevar_M_3, LaTeX]:  #157 (line in Coconut source)
    """
    extractLaTeX_ :: Monad m => LaTeXT m a -> LaTeXT m LaTeX
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(extractLaTeX(asLaTeXT(m)).__fmap__)(_coconut.operator.itemgetter((1)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractLaTeX_)  #157 (line in Coconut source)


def textell(l: _coconut.typing.Union[str, LaTeX]) -> LaTeXT[T.Any, Unit]:  #164 (line in Coconut source)
    """
    textell :: Monad m => LaTeX -> LaTeXT m ()
    -- writes LaTeX, or a str
    """  #168 (line in Coconut source)
    return LaTeXT(tell(_Pieces(toLaTeXC(l))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textell)  #164 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def liftFun(func: _coconut.typing.Callable[[LaTeX], LaTeX], m: LaTeXT[_coconut_typevar_M_4, _coconut_typevar_A_3]) -> LaTeXT[_coconut_typevar_M_4, _coconut_typevar_A_3]:  #172 (line in Coconut source)
    """
    liftFun :: Monad m => (LaTeX -> LaTeX) -> LaTeXT m a -> LaTeXT m a
    -- changes what an action writes
    """  #176 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(textell(func(l)).__fmap__(const(a))) for [a, l] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #178 (line in Coconut source)
    else:  #177 (line in Coconut source)
        @_coconut_tco  #177 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #177 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #177 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #177 (line in Coconut source)
                a = _coconut.unmatched  #178 (line in Coconut source)
                l = _coconut.unmatched  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #177 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #177 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #177 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #177 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_5[1]  #177 (line in Coconut source)
            if _coconut_match_kwargs:  #177 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
            a = _coconut_match_set_name_a  #177 (line in Coconut source)
            l = _coconut_match_set_name_l  #177 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #177 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, l))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
            return _coconut_tail_call_of(textell(func(l)).__fmap__)(const(a))  #178 (line in Coconut source)

    return _coconut_tail_call_of(extractLaTeX(asLaTeXT(m)).__bind__)(  #177 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(textell(func(l)).__fmap__(const(a))) for [a, l] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftFun)  #172 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def liftOp(  #182 (line in Coconut source)
    op: _coconut.typing.Callable[[LaTeX, LaTeX], LaTeX],  #183 (line in Coconut source)
    m: LaTeXT[_coconut_typevar_M_5, T.Any],  #184 (line in Coconut source)
    n: LaTeXT[_coconut_typevar_M_5, _coconut_typevar_B_0]  #185 (line in Coconut source)
    ) -> LaTeXT[_coconut_typevar_M_5, _coconut_typevar_B_0]:  #186 (line in Coconut source)
    """
    liftOp :: Monad m => (LaTeX -> LaTeX -> LaTeX) -> LaTeXT m a -> LaTeXT m b -> LaTeXT m b
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(extractLaTeX_(m).__bind__)(lambda l: liftFun(_coconut_partial(op, l), n))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftOp)  #182 (line in Coconut source)


def mapLaTeXT(func: _coconut.typing.Callable[[T.Any], T.Any], m: LaTeXT[T.Any, T.Any]) -> LaTeXT[T.Any, T.Any]:  #193 (line in Coconut source)
    """
    mapLaTeXT :: (m (a, LaTeX) -> m (a, LaTeX)) -> LaTeXT m a -> LaTeXT m a
    """  #196 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, _Pieces(l))) for [a, l] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #199 (line in Coconut source)
    else:  #197 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #197 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #197 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #197 (line in Coconut source)
                a = _coconut.unmatched  #199 (line in Coconut source)
                l = _coconut.unmatched  #199 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #197 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #197 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_6[1]  #197 (line in Coconut source)
            if _coconut_match_kwargs:  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, l))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
            a = _coconut_match_set_name_a  #197 (line in Coconut source)
            l = _coconut_match_set_name_l  #197 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #197 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, l))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
            return (a, _Pieces(l))  #199 (line in Coconut source)

    return LaTeXT(  #197 (line in Coconut source)
        WriterT(  #198 (line in Coconut source)
            fmap((((lambda _coconut_lambda_arg_0: ([((a, _Pieces(l))) for [a, l] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), func(runLaTeXT(m)))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLaTeXT)  #193 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def rendertexM(x: T.Any) -> LaTeXT[T.Any, Unit]:  #204 (line in Coconut source)
    """
    rendertexM :: (Render a, Monad m) => a -> LaTeXT m ()
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(textell)(rendertex(x))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendertexM)  #204 (line in Coconut source)


__all__ = [  #211 (line in Coconut source)
    "asLaTeXT",  #212 (line in Coconut source)
    "execLaTeXM",  #213 (line in Coconut source)
    "execLaTeXT",  #214 (line in Coconut source)
    "execLaTeXTWarn",  #215 (line in Coconut source)
    "extractLaTeX",  #216 (line in Coconut source)
    "extractLaTeX_",  #217 (line in Coconut source)
    "LaTeXM",  #218 (line in Coconut source)
    "LaTeXT",  #219 (line in Coconut source)
    "LaTeXT_",  #220 (line in Coconut source)
    "liftFun",  #221 (line in Coconut source)
    "liftOp",  #222 (line in Coconut source)
    "mapLaTeXT",  #223 (line in Coconut source)
    "rendertexM",  #224 (line in Coconut source)
    "runLaTeXM",  #225 (line in Coconut source)
    "runLaTeXT",  #226 (line in Coconut source)
    "textell"]  #227 (line in Coconut source)
