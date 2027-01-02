#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xede741a7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Trifecta/Result.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Trifecta.Result: what a parser gives, and how errors are explained.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Prettyprinter import Doc  #8 (line in Coconut source)
from prelude.Prettyprinter import annotate  #8 (line in Coconut source)
from prelude.Prettyprinter import fillSep  #8 (line in Coconut source)
from prelude.Prettyprinter import nest  #8 (line in Coconut source)
from prelude.Prettyprinter import pretty  #8 (line in Coconut source)
from prelude.Prettyprinter import punctuate  #8 (line in Coconut source)
from prelude.Prettyprinter import vsep  #8 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #8 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Red  #11 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import color  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Delta  #13 (line in Coconut source)
from prelude.Text.Trifecta.Delta import delta  #13 (line in Coconut source)
from prelude.Text.Trifecta.Delta import prettyDelta  #13 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Rendering  #14 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import nullRendering  #14 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import prettyRendering  #14 (line in Coconut source)


class Err(_coconut.NamedTuple("Err", [("reason", '_coconut.typing.Optional[Doc]'), ("footnotes", '_coconut.typing.Sequence[Doc]'), ("expected", 'T.FrozenSet[str]'), ("finalDeltas", '_coconut.typing.Sequence[Delta]')])):  #17 (line in Coconut source)
    """
    data Err = Err
      { _reason      :: Maybe (Doc AnsiStyle)
      , _footnotes   :: [Doc AnsiStyle]
      , _expected    :: Set String
      , _finalDeltas :: [Delta]
      }
    -- what goes into an error's message: what's wrong, what to write below
    --  the line, and what could have been there instead
    """  #32 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('reason', 'footnotes', 'expected', 'finalDeltas')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        reason: _coconut.typing.Optional[Doc]  #17 (line in Coconut source)
        footnotes: _coconut.typing.Sequence[Doc]  #17 (line in Coconut source)
        expected: T.FrozenSet[str]  #17 (line in Coconut source)
        finalDeltas: _coconut.typing.Sequence[Delta]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason, footnotes, expected, finalDeltas,) = _coconut.data_field_getters(4)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    def __new__(cls,  #17 (line in Coconut source)
        reason: _coconut.typing.Optional[Doc]=None,  #18 (line in Coconut source)
        footnotes: _coconut.typing.Sequence[Doc]=(),  #19 (line in Coconut source)
        expected: T.FrozenSet[str]=_coconut.frozenset(),  #20 (line in Coconut source)
        finalDeltas: _coconut.typing.Sequence[Delta]=()):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (reason, footnotes, expected, finalDeltas))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #17 (line in Coconut source)
        _field_defaults = {"reason": __new__.__defaults__[0], "footnotes": __new__.__defaults__[1], "expected": __new__.__defaults__[2], "finalDeltas": __new__.__defaults__[3]}  #17 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    def __mempty__() -> Err:  #35 (line in Coconut source)
        return Err()  #35 (line in Coconut source)


    def __mappend__(self, other: Err) -> Err:  #37 (line in Coconut source)
        return Err(  #38 (line in Coconut source)
            (self.reason if (__coconut_none_coalesce_0__ := other.reason) is None else __coconut_none_coalesce_0__),  #39 (line in Coconut source)
            other.footnotes if other.reason is not None  #40 (line in Coconut source)
            else self.footnotes if self.reason is not None  #41 (line in Coconut source)
            else (*other.footnotes, *self.footnotes),  #42 (line in Coconut source)
            self.expected | other.expected,  #43 (line in Coconut source)
            (*self.finalDeltas, *other.finalDeltas))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason', 'footnotes', 'expected', 'finalDeltas'))  #38 (line in Coconut source)

def failed(msg: str) -> Err:  #48 (line in Coconut source)
    """
    failed :: String -> Err
    """  #51 (line in Coconut source)
    return Err(reason=fillSep(map(pretty, msg.split())))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failed)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def explain(r: Rendering, err: Err) -> Doc:  #55 (line in Coconut source)
    """
    explain :: Rendering -> Err -> Doc AnsiStyle
    """  #58 (line in Coconut source)
    _coconut_where_names_0 = sorted(err.expected)  #68 (line in Coconut source)
    _coconut_where_expecting_0 = (_coconut_op_U3c_U2b_U3e)(pretty("expected:"), fillSep(punctuate(  #69 (line in Coconut source)
        pretty(","),  #70 (line in Coconut source)
        [*map(pretty, ["space",] if _coconut_where_names_0 == ["",] else filter(None, _coconut_where_names_0)),])))  #71 (line in Coconut source)
    _coconut_where_reason_0 = (fillSep([pretty("unspecified"), pretty("error")]) if (__coconut_none_coalesce_1__ := err.reason) is None else __coconut_none_coalesce_1__)  #73 (line in Coconut source)
    _coconut_where_text_0 = (_coconut_where_reason_0 if not _coconut_where_names_0 else (_coconut_op_U3c_U3e)(_coconut_where_reason_0, ((_coconut_op_U3c_U2b_U3e)(  #74 (line in Coconut source)
        pretty(","), _coconut_where_expecting_0))) if err.reason is not None  #76 (line in Coconut source)
        else _coconut_where_expecting_0)  #77 (line in Coconut source)


    return _coconut_tail_call_of(vsep)([((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U3e)(  #59 (line in Coconut source)
            prettyDelta(delta(r)), pretty(":")), ((_coconut_op_U3c_U3e)(  #61 (line in Coconut source)
            annotate(color(Red()), pretty("error")), pretty(":")))),  #62 (line in Coconut source)
            nest(4, _coconut_where_text_0))),  #63 (line in Coconut source)
        *([] if nullRendering(r) else [prettyRendering(r),]),  #65 (line in Coconut source)
        *err.footnotes])  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(explain)  #55 (line in Coconut source)


class ErrInfo(_coconut.NamedTuple("ErrInfo", [("errDoc", 'Doc'), ("errDeltas", '_coconut.typing.Sequence[Delta]')])):  #81 (line in Coconut source)
    """
    data ErrInfo = ErrInfo { _errDoc :: Doc AnsiStyle, _errDeltas :: [Delta] }
    -- an error's message, and the places that it's about
    """  #85 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('errDoc', 'errDeltas')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        errDoc: Doc  #81 (line in Coconut source)
        errDeltas: _coconut.typing.Sequence[Delta]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errDoc, errDeltas,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls, errDoc: Doc, errDeltas: _coconut.typing.Sequence[Delta]=()):  #81 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (errDoc, errDeltas))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #81 (line in Coconut source)
        _field_defaults = {"errDeltas": __new__.__defaults__[0]}  #81 (line in Coconut source)

    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> ErrInfo:  #88 (line in Coconut source)
        return ErrInfo(pretty(""), ())  #88 (line in Coconut source)


    def __mappend__(self, other: ErrInfo) -> ErrInfo:  #90 (line in Coconut source)
        return ErrInfo(  #91 (line in Coconut source)
            vsep([self.errDoc, other.errDoc]),  #92 (line in Coconut source)
            max(self.errDeltas, other.errDeltas, key=tuple))  #93 (line in Coconut source)


    def __str__(self) -> str:  #96 (line in Coconut source)
        return str(self.errDoc)  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errDoc', 'errDeltas'))  #96 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any]'  #99 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
    """
    data Result a = Success a | Failure ErrInfo
    """  #102 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure')  #99 (line in Coconut source)

    @staticmethod  #107 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Result[_coconut_typevar_B_0]:  #108 (line in Coconut source)
        return Success(x)  #108 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    def __empty__() -> Result[T.Any]:  #111 (line in Coconut source)
        return Failure(ErrInfo.__mempty__())  #111 (line in Coconut source)


    if TYPE_CHECKING:  #113 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Result[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #113 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #113 (line in Coconut source)
                    pass  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #113 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #115 (line in Coconut source)
                x = self.x  #115 (line in Coconut source)
                return Success(func(x))  #115 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #116 (line in Coconut source)
                error = self.error  #116 (line in Coconut source)
                return Failure(error)  #116 (line in Coconut source)

            raise _coconut.NotImplementedError  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #113 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #113 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #113 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #115 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Success and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #115 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #115 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    func = _coconut_match_set_name_func  #115 (line in Coconut source)

                    return Success(func(x))  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2:  #116 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #116 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Failure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #116 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_error = _coconut_match_temp_4[0]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    error = _coconut_match_set_name_error  #116 (line in Coconut source)

                    return Failure(error)  #116 (line in Coconut source)


            if _coconut_match_check_0 is False:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




    if TYPE_CHECKING:  #118 (line in Coconut source)
        @_coconut_tco  #118 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #118 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #118 (line in Coconut source)
                    pass  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #118 (line in Coconut source)
            _coconut_case_item_0 = other  #120 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.bool():  #120 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Failure)  #120 (line in Coconut source)
                e1 = self.error  #120 (line in Coconut source)
                e2 = _coconut_case_item_0.error  #120 (line in Coconut source)
                return Failure(_both(e1, e2))  #120 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #121 (line in Coconut source)
                error = self.error  #121 (line in Coconut source)
                return Failure(error)  #121 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #122 (line in Coconut source)
                func = self.x  #122 (line in Coconut source)
                return other.__fmap__(func)  #122 (line in Coconut source)

            raise _coconut.NotImplementedError  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        @_coconut_tco  #118 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #118 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #118 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #118 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
            if not _coconut_match_check_1:  #120 (line in Coconut source)
                if not TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Failure)) if _coconut_match_args_len == 2 else False  #120 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #120 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #120 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Failure))) and (_coconut.isinstance(_coconut_match_temp_6, Failure)):  #120 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Failure and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Failure, 'Failure', 1)  #120 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Failure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Failure, 'Failure', 1)  #120 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #120 (line in Coconut source)
                                _coconut_match_set_name_e1 = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                                _coconut_match_set_name_e2 = _coconut_match_temp_8[0]  #120 (line in Coconut source)
                                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                    _coconut_match_check_1 = True  #120 (line in Coconut source)
                    if _coconut_match_check_1:  #120 (line in Coconut source)
                        e1 = _coconut_match_set_name_e1  #120 (line in Coconut source)
                        e2 = _coconut_match_set_name_e2  #120 (line in Coconut source)

                        return Failure(_both(e1, e2))  #120 (line in Coconut source)

            if not _coconut_match_check_1:  #121 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #121 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Failure)):  #121 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Failure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #121 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #121 (line in Coconut source)
                                _coconut_match_set_name_error = _coconut_match_temp_10[0]  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_1 = True  #121 (line in Coconut source)
                    if _coconut_match_check_1:  #121 (line in Coconut source)
                        error = _coconut_match_set_name_error  #121 (line in Coconut source)

                        return Failure(error)  #121 (line in Coconut source)

            if not _coconut_match_check_1:  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Success):  #122 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Success and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Success, 'Success', 1)  #122 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_12  #122 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_1 = True  #122 (line in Coconut source)
                if _coconut_match_check_1:  #122 (line in Coconut source)
                    func = _coconut_match_set_name_func  #122 (line in Coconut source)
                    other = _coconut_match_set_name_other  #122 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(func)  #122 (line in Coconut source)


            if _coconut_match_check_1 is False:  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




    if TYPE_CHECKING:  #124 (line in Coconut source)
        @_coconut_tco  #124 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_B_2]]) -> Result[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #124 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #124 (line in Coconut source)
                    pass  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #124 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #126 (line in Coconut source)
                x = self.x  #126 (line in Coconut source)
                return func(x)  #126 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #127 (line in Coconut source)
                error = self.error  #127 (line in Coconut source)
                return Failure(error)  #127 (line in Coconut source)

            raise _coconut.NotImplementedError  #124 (line in Coconut source)
    else:  #124 (line in Coconut source)
        @_coconut_tco  #124 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #124 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #124 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #124 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #124 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
            if not _coconut_match_check_2:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Success):  #126 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Success and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 1)  #126 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15  #126 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #126 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_2 = True  #126 (line in Coconut source)
                if _coconut_match_check_2:  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)
                    func = _coconut_match_set_name_func  #126 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #126 (line in Coconut source)

            if not _coconut_match_check_2:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 2:  #127 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Failure):  #127 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Failure and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Failure, 'Failure', 1)  #127 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #127 (line in Coconut source)
                            _coconut_match_set_name_error = _coconut_match_temp_18[0]  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_2 = True  #127 (line in Coconut source)
                if _coconut_match_check_2:  #127 (line in Coconut source)
                    error = _coconut_match_set_name_error  #127 (line in Coconut source)

                    return Failure(error)  #127 (line in Coconut source)


            if _coconut_match_check_2 is False:  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




    if TYPE_CHECKING:  #129 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]], other: Result[_coconut_typevar_B_3]) -> Result[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)

            if _coconut.isinstance(self, Failure) and _coconut.isinstance(other, Failure):  #131 (line in Coconut source)
                e1 = self.error  #131 (line in Coconut source)
                e2 = other.error  #131 (line in Coconut source)
                return Failure(_both(e1, e2))  #131 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #132 (line in Coconut source)
                _coconut_case_other_0 = _coconut_sentinel  #132 (line in Coconut source)
                return _coconut_case_other_0  #132 (line in Coconut source)
            result = self  #133 (line in Coconut source)
            return result  #133 (line in Coconut source)

    else:  #129 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #129 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #129 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #129 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #129 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
            if not _coconut_match_check_3:  #131 (line in Coconut source)
                if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_19, Failure)) and (_coconut.isinstance(_coconut_match_temp_20, Failure)):  #131 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Failure and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Failure, 'Failure', 1)  #131 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Failure and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Failure, 'Failure', 1)  #131 (line in Coconut source)
                        if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #131 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_21[0]  #131 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_22[0]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_3 = True  #131 (line in Coconut source)
                if _coconut_match_check_3:  #131 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #131 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #131 (line in Coconut source)

                    return Failure(_both(e1, e2))  #131 (line in Coconut source)

            if not _coconut_match_check_3:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Failure):  #132 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Failure and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, Failure, 'Failure', 1)  #132 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_24  #132 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_3 = True  #132 (line in Coconut source)
                if _coconut_match_check_3:  #132 (line in Coconut source)
                    other = _coconut_match_set_name_other  #132 (line in Coconut source)

                    return other  #132 (line in Coconut source)

            if not _coconut_match_check_3:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_3 = True  #133 (line in Coconut source)
                if _coconut_match_check_3:  #133 (line in Coconut source)
                    result = _coconut_match_set_name_result  #133 (line in Coconut source)

                    return result  #133 (line in Coconut source)


            if _coconut_match_check_3 is False:  #129 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[B]', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




    def __toList__(self: _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
        return [self.x,] if (_coconut.isinstance)(self, Success) else []  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #99 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __match_args__ = ('x',)  #103 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #103 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('x',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        x: _coconut_typevar_A_0  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #103 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['ErrInfo'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
        __match_args__ = ('error',)  #104 (line in Coconut source)
        def __new__(cls, error: 'ErrInfo') -> 'Failure[_coconut.typing.Any]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def error(self) -> 'ErrInfo':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.NamedTuple("Failure", [("error", 'ErrInfo')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
class Failure(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_A_0], _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('error',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        error: ErrInfo  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #104 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Success[_coconut_typevar_A_0], Failure[_coconut_typevar_A_0]]  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Failure)  #99 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #99 (line in Coconut source)
    Result = _coconut_union_Result  #99 (line in Coconut source)

def _both(e1: ErrInfo, e2: ErrInfo) -> ErrInfo:  #139 (line in Coconut source)
    return ErrInfo(vsep([e1.errDoc, e2.errDoc]), (*e1.errDeltas, *e2.errDeltas))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #139 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #143 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def foldResult(onFailure: _coconut.typing.Callable[[ErrInfo], _coconut_typevar_B_4], onSuccess: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_4], result: Result[_coconut_typevar_A_1]) -> _coconut_typevar_B_4:  #143 (line in Coconut source)
        """
    foldResult :: (ErrInfo -> b) -> (a -> b) -> Result a -> b
    """  #143 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #143 (line in Coconut source)
            if _coconut.isinstance(result, Failure) or _coconut.isinstance(result, Success):  #143 (line in Coconut source)
                pass  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                _coconut.match_must_be_total(result)  #143 (line in Coconut source)
        if _coconut.isinstance(result, Failure):  #148 (line in Coconut source)
            error = result.error  #148 (line in Coconut source)
            f = onFailure  #148 (line in Coconut source)
            return f(error)  #148 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #149 (line in Coconut source)
            x = result.x  #149 (line in Coconut source)
            g = onSuccess  #149 (line in Coconut source)
            return g(x)  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('3 onFailure, onSuccess, result')  #143 (line in Coconut source)
    def foldResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    foldResult :: (ErrInfo -> b) -> (a -> b) -> Result a -> b
    """  #143 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_4:  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Failure):  #148 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Failure and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Failure, 'Failure', 1)  #148 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_error = _coconut_match_temp_27[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_4 = True  #148 (line in Coconut source)
            if _coconut_match_check_4:  #148 (line in Coconut source)
                f = _coconut_match_set_name_f  #148 (line in Coconut source)
                error = _coconut_match_set_name_error  #148 (line in Coconut source)

                return _coconut_tail_call_of(f)(error)  #148 (line in Coconut source)

        if not _coconut_match_check_4:  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #149 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Success):  #149 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Success and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Success, 'Success', 1)  #149 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_4 = True  #149 (line in Coconut source)
            if _coconut_match_check_4:  #149 (line in Coconut source)
                g = _coconut_match_set_name_g  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(g)(x)  #149 (line in Coconut source)



        if _coconut_match_check_4 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldResult[A, B]', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def resultToMaybe(result: Result[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #152 (line in Coconut source)
    """What a parser gave, without its error."""  #153 (line in Coconut source)
    return _coconut_tail_call_of(foldResult)(lambda _: nothing, Just, result)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultToMaybe)  #152 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Err",  #158 (line in Coconut source)
    "ErrInfo",  #159 (line in Coconut source)
    "explain",  #160 (line in Coconut source)
    "failed",  #161 (line in Coconut source)
    "Failure",  #162 (line in Coconut source)
    "foldResult",  #163 (line in Coconut source)
    "Result",  #164 (line in Coconut source)
    "resultToMaybe",  #165 (line in Coconut source)
    "Success"]  #166 (line in Coconut source)
