#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa554fded

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Language/Reify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Language.Reify: what a specification's streams are made of, as a
Copilot.Core.Spec, where a stream that's used in several places, or by itself, is only
there once. This is also where mistakes are found that types can't show (what
Copilot.Language.Analyze does in Haskell).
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.inttree import insert  #13 (line in Coconut source)
from prelude.base.inttree import lookup  #13 (line in Coconut source)
from prelude.base.inttree import Tree  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.Control.Monad.State import get  #15 (line in Coconut source)
from prelude.Control.Monad.State import modify  #15 (line in Coconut source)
from prelude.Control.Monad.State import put  #15 (line in Coconut source)
from prelude.Control.Monad.State import runState  #15 (line in Coconut source)
from prelude.Control.Monad.State import State  #15 (line in Coconut source)
from prelude.Copilot import Core as _C  #16 (line in Coconut source)
from prelude.Copilot.Core import CopilotError  #17 (line in Coconut source)
from prelude.Copilot.Core import showPython  #17 (line in Coconut source)
from prelude.Copilot.Language import Operators as _O  #18 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #19 (line in Coconut source)
from prelude.Copilot.Language.Spec import Exists  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Forall  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Observer  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import observers  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Prop  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import properties  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Property  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import runSpec  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Spec  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import Trigger  #20 (line in Coconut source)
from prelude.Copilot.Language.Spec import triggers  #20 (line in Coconut source)


class AnalyzeException(CopilotError):  #35 (line in Coconut source)
    """data AnalyzeException -- what's wrong with a specification"""  #36 (line in Coconut source)
    about = ""  #37 (line in Coconut source)

    def __init__(self, *args: T.Any):  #39 (line in Coconut source)
        super().__init__(f"Copilot error: {self.about.format(*args)}")  #40 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #40 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

class DropAppliedToNonAppend(AnalyzeException):  #43 (line in Coconut source)
    about = "Drop applied to non-append operation!"  #44 (line in Coconut source)


class DropIndexOverflow(AnalyzeException):  #47 (line in Coconut source)
    about = "Drop index overflow!"  #48 (line in Coconut source)


class DropMaxViolation(AnalyzeException):  #51 (line in Coconut source)
    about = "Maximum drop violation (4294967295)!"  #52 (line in Coconut source)


class TooMuchRecursion(AnalyzeException):  #55 (line in Coconut source)
    about = (  #56 (line in Coconut source)
        "You have exceeded the limit of {} streams in a specification. Likely, you have a function that "  #57 (line in Coconut source)
        + "makes another stream each time it's called, and calls itself, like\n\n"  #58 (line in Coconut source)
        + "  def nats() = [Word32(0)] ++ (() => nats() + 1)\n\n"  #59 (line in Coconut source)
        + "where the stream has to be made only once, like\n\n"  #60 (line in Coconut source)
        + "  nats: Stream[Word32] = [Word32(0)] ++ (() => nats + 1)")  #61 (line in Coconut source)


class DifferentTypes(AnalyzeException):  #65 (line in Coconut source)
    about = (  #66 (line in Coconut source)
        "The external symbol '{}' has been declared to have two different types ({} and {})!")  #67 (line in Coconut source)


maxRecursion = 10000  #71 (line in Coconut source)


class _Found(_coconut.NamedTuple("_Found", [("nextId", 'int'), ("ids", 'Tree'), ("externs", 'T.Mapping[str, T.Any]'), ("streams", 'T.Any')])):  #74 (line in Coconut source)
    """What has been found so far: streams are in pairs of the last one and those before it."""  #81 (line in Coconut source)


    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('nextId', 'ids', 'externs', 'streams')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        nextId: int  #74 (line in Coconut source)
        ids: Tree  #74 (line in Coconut source)
        externs: T.Mapping[str, T.Any]  #74 (line in Coconut source)
        streams: T.Any  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nextId, ids, externs, streams,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls,  #74 (line in Coconut source)
        nextId: int=0,  #75 (line in Coconut source)
        # (by the id of each stream, which is kept with its number, so that no other gets that id)
        ids: Tree=None,  #77 (line in Coconut source)
        externs: T.Mapping[str, T.Any]=_coconut_frozendict(),  #78 (line in Coconut source)
        streams: T.Any=()):  #79 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nextId, ids, externs, streams))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #74 (line in Coconut source)
        _field_defaults = {"nextId": __new__.__defaults__[0], "ids": __new__.__defaults__[1], "externs": __new__.__defaults__[2], "streams": __new__.__defaults__[3]}  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nextId', 'ids', 'externs', 'streams'))  #74 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    _Reify = _coconut.TypeAliasType("_Reify", 'State[_Found, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _Reify = _coconut_type_alias('_Reify', 'State[_Found, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #84 (line in Coconut source)



@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def _new_id() -> _Reify[int]:  #88 (line in Coconut source)
    found = await get  #89 (line in Coconut source)
    await put(found._replace(nextId=found.nextId + 1))  #90 (line in Coconut source)
    return pure(found.nextId)  #91 (line in Coconut source)



@do  #94 (line in Coconut source)
@_coconut_lazy_annotated  #95 (line in Coconut source)
async def _expr(stream: Stream[T.Any], names: T.Mapping[object, str]) -> _Reify[_C.Expr]:  #95 (line in Coconut source)
    """mkExpr, where names has those of local streams."""  #96 (line in Coconut source)
    return _node(stream, stream.streamType, stream.streamNode, names)  #97 (line in Coconut source)



if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def _node(stream: Stream[T.Any], tp: T.Any, node: _O.Node, names: T.Mapping[object, str]) -> _Reify[_C.Expr]:  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Append, 2)[0] or _O.Append) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Const, 1)[0] or _O.Const) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Drop, 2)[0] or _O.Drop) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Extern, 2)[0] or _O.Extern) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Local, 3)[0] or _O.Local) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Var, 1)[0] or _O.Var) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Op1, 2)[0] or _O.Op1) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Op2, 3)[0] or _O.Op2) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Op3, 4)[0] or _O.Op3) or _coconut.isinstance(node, _coconut.unhandled_data_type(_O.Label, 2)[0] or _O.Label):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(node)  #100 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _O.Append, '_O.Append', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _O.Const, '_O.Const', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _O.Drop, '_O.Drop', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _O.Extern, '_O.Extern', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _O.Local, '_O.Local', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _O.Var, '_O.Var', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _O.Op1, '_O.Op1', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _O.Op2, '_O.Op2', 3)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _O.Op3, '_O.Op3', 4)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _O.Label, '_O.Label', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(node, _O.Append):  #107 (line in Coconut source)
            _coconut_case_node_0 = node  #107 (line in Coconut source)
            return _stream(stream, tp, _coconut_case_node_0).__fmap__(  #107 (line in Coconut source)
                lambda number: _C.Drop(tp, 0, number))  #108 (line in Coconut source)
        if _coconut.isinstance(node, _O.Const):  #110 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(_O.Const)(node))[0]  #110 (line in Coconut source)
            return pure(_C.Const(tp, value))  #110 (line in Coconut source)
        if _coconut.isinstance(node, _O.Drop):  #111 (line in Coconut source)
            amount = _coconut.data_fields_tuple(_coconut.fields_of(_O.Drop)(node))[0]  #111 (line in Coconut source)
            _coconut_case_stream_0 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Drop)(node))[1]  #111 (line in Coconut source)
            return _dropped(  #111 (line in Coconut source)
                tp, amount, _coconut_case_stream_0, _coconut_case_stream_0.streamNode)  #112 (line in Coconut source)
        if _coconut.isinstance(node, _O.Extern):  #114 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(_O.Extern)(node))[0]  #114 (line in Coconut source)
            samples = _coconut.data_fields_tuple(_coconut.fields_of(_O.Extern)(node))[1]  #114 (line in Coconut source)
            return _extern(tp, name, samples)  #114 (line in Coconut source)
        if _coconut.isinstance(node, _O.Local):  #115 (line in Coconut source)
            bound = _coconut.data_fields_tuple(_coconut.fields_of(_O.Local)(node))[0]  #115 (line in Coconut source)
            _coconut_case_token_0 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Local)(node))[1]  #115 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(_O.Local)(node))[2]  #115 (line in Coconut source)
            return _local(  #115 (line in Coconut source)
                tp, bound, _coconut_case_token_0, body, names)  #116 (line in Coconut source)
        if _coconut.isinstance(node, _O.Var):  #118 (line in Coconut source)
            _coconut_case_token_1 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Var)(node))[0]  #118 (line in Coconut source)
            return pure(_C.Var(tp, names[_coconut_case_token_1]))  #118 (line in Coconut source)
        if _coconut.isinstance(node, _O.Op1):  #119 (line in Coconut source)
            _coconut_case_op_0 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op1)(node))[0]  #119 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op1)(node))[1]  #119 (line in Coconut source)
            return _expr(_coconut_case_x_0, names).__fmap__(lambda a: _C.Op1(_coconut_case_op_0, a))  #119 (line in Coconut source)
        if _coconut.isinstance(node, _O.Op2):  #120 (line in Coconut source)
            _coconut_case_op_1 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op2)(node))[0]  #120 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op2)(node))[1]  #120 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op2)(node))[2]  #120 (line in Coconut source)
            return _op2(_coconut_case_op_1, _coconut_case_x_1, _coconut_case_y_0, names)  #120 (line in Coconut source)
        if _coconut.isinstance(node, _O.Op3):  #121 (line in Coconut source)
            _coconut_case_op_2 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op3)(node))[0]  #121 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op3)(node))[1]  #121 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op3)(node))[2]  #121 (line in Coconut source)
            z = _coconut.data_fields_tuple(_coconut.fields_of(_O.Op3)(node))[3]  #121 (line in Coconut source)
            return _op3(_coconut_case_op_2, _coconut_case_x_2, _coconut_case_y_1, z, names)  #121 (line in Coconut source)
        if _coconut.isinstance(node, _O.Label):  #122 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(_O.Label)(node))[0]  #122 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(_O.Label)(node))[1]  #122 (line in Coconut source)
            return (_expr(_coconut_case_x_3, names).__fmap__(lambda a: _C.Label(tp, text, a)))  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 stream, tp, node, names', {"stream": 'Stream[T.Any]', "tp": 'T.Any', "node": '_O.Node', "names": 'T.Mapping[object, str]', "return": '_Reify[_C.Expr]'})  #100 (line in Coconut source)
    def _node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("stream" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ("node" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #107 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_args[2]  #107 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #107 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_0, _O.Append):  #107 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _O.Append, '_O.Append', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #107 (line in Coconut source)
                        _coconut_match_check_0 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, _O.Append, '_O.Append', 2, ())  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #107 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #107 (line in Coconut source)
                node = _coconut_match_set_name_node  #107 (line in Coconut source)

                return _coconut_tail_call_of(_stream(stream, tp, node).__fmap__)(  #107 (line in Coconut source)
                    lambda number: _C.Drop(tp, 0, number))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #110 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_2, _O.Const):  #110 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _O.Const, '_O.Const', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, _O.Const, '_O.Const', 1, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #110 (line in Coconut source)
                value = _coconut_match_set_name_value  #110 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_C.Const(tp, value))  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_4, _O.Drop):  #111 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _O.Drop, '_O.Drop', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_amount = _coconut_match_temp_5[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_5[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, _O.Drop, '_O.Drop', 2, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #111 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #111 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #111 (line in Coconut source)

                return _coconut_tail_call_of(_dropped)(  #111 (line in Coconut source)
                    tp, amount, stream, stream.streamNode)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #114 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #114 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_6, _O.Extern):  #114 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, _O.Extern, '_O.Extern', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_samples = _coconut_match_temp_7[1]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #114 (line in Coconut source)
                        _coconut_match_check_0 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, _O.Extern, '_O.Extern', 2, ())  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #114 (line in Coconut source)
                name = _coconut_match_set_name_name  #114 (line in Coconut source)
                samples = _coconut_match_set_name_samples  #114 (line in Coconut source)

                return _coconut_tail_call_of(_extern)(tp, name, samples)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #115 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #115 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_8, _O.Local):  #115 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, _O.Local, '_O.Local', 3)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_9  #115 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_bound = _coconut_match_temp_10[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_10[1]  #115 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_10[2]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #115 (line in Coconut source)
                        _coconut_match_check_0 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, _O.Local, '_O.Local', 3, ())  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #115 (line in Coconut source)
                bound = _coconut_match_set_name_bound  #115 (line in Coconut source)
                token = _coconut_match_set_name_token  #115 (line in Coconut source)
                body = _coconut_match_set_name_body  #115 (line in Coconut source)
                names = _coconut_match_set_name_names  #115 (line in Coconut source)

                return _coconut_tail_call_of(_local)(  #115 (line in Coconut source)
                    tp, bound, token, body, names)  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #118 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #118 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #118 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _O.Var):  #118 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, _O.Var, '_O.Var', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_12  #118 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_13[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, _O.Var, '_O.Var', 1, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #118 (line in Coconut source)
                token = _coconut_match_set_name_token  #118 (line in Coconut source)
                names = _coconut_match_set_name_names  #118 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_C.Var(tp, names[token]))  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #119 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #119 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_14, _O.Op1):  #119 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, _O.Op1, '_O.Op1', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_15  #119 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_16[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, _O.Op1, '_O.Op1', 2, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                op = _coconut_match_set_name_op  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                names = _coconut_match_set_name_names  #119 (line in Coconut source)

                return _coconut_tail_call_of(_expr(x, names).__fmap__)(lambda a: _C.Op1(op, a))  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #120 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #120 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_17, _O.Op2):  #120 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, _O.Op2, '_O.Op2', 3)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_18  #120 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_19[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[1]  #120 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[2]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #120 (line in Coconut source)
                        _coconut_match_check_0 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, _O.Op2, '_O.Op2', 3, ())  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                op = _coconut_match_set_name_op  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                y = _coconut_match_set_name_y  #120 (line in Coconut source)
                names = _coconut_match_set_name_names  #120 (line in Coconut source)

                return _coconut_tail_call_of(_op2)(op, x, y, names)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #121 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #121 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_20, _O.Op3):  #121 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, _O.Op3, '_O.Op3', 4)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_21  #121 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_22[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[1]  #121 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_22[2]  #121 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_22[3]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #121 (line in Coconut source)
                        _coconut_match_check_0 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, _O.Op3, '_O.Op3', 4, ())  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                op = _coconut_match_set_name_op  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                y = _coconut_match_set_name_y  #121 (line in Coconut source)
                z = _coconut_match_set_name_z  #121 (line in Coconut source)
                names = _coconut_match_set_name_names  #121 (line in Coconut source)

                return _coconut_tail_call_of(_op3)(op, x, y, z, names)  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("names" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #122 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("names")  #122 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_23, _O.Label):  #122 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, _O.Label, '_O.Label', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_24  #122 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_25[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #122 (line in Coconut source)
                        _coconut_match_check_0 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, _O.Label, '_O.Label', 2, ())  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #122 (line in Coconut source)
                text = _coconut_match_set_name_text  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                names = _coconut_match_set_name_names  #122 (line in Coconut source)

                return _coconut_tail_call_of(_expr(x, names).__fmap__)(lambda a: _C.Label(tp, text, a))  #123 (line in Coconut source)



        if not _coconut_match_check_0:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _node', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #100 (line in Coconut source)




@do  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
async def _op2(  #128 (line in Coconut source)
    op: T.Any,  #129 (line in Coconut source)
    x: Stream[T.Any],  #130 (line in Coconut source)
    y: Stream[T.Any],  #131 (line in Coconut source)
    names: T.Mapping[object, str]  #132 (line in Coconut source)
    ) -> _Reify[_C.Expr]:  #133 (line in Coconut source)
    a = await _expr(x, names)  #134 (line in Coconut source)
    b = await _expr(y, names)  #135 (line in Coconut source)
    return pure(_C.Op2(op, a, b))  #136 (line in Coconut source)



@do  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def _op3(  #140 (line in Coconut source)
    op: T.Any,  #141 (line in Coconut source)
    x: Stream[T.Any],  #142 (line in Coconut source)
    y: Stream[T.Any],  #143 (line in Coconut source)
    z: Stream[T.Any],  #144 (line in Coconut source)
    names: T.Mapping[object, str]  #145 (line in Coconut source)
    ) -> _Reify[_C.Expr]:  #146 (line in Coconut source)
    a = await _expr(x, names)  #147 (line in Coconut source)
    b = await _expr(y, names)  #148 (line in Coconut source)
    c = await _expr(z, names)  #149 (line in Coconut source)
    return pure(_C.Op3(op, a, b, c))  #150 (line in Coconut source)



@do  #153 (line in Coconut source)
@_coconut_lazy_annotated  #154 (line in Coconut source)
async def _local(  #154 (line in Coconut source)
    tp: T.Any,  #155 (line in Coconut source)
    bound: Stream[T.Any],  #156 (line in Coconut source)
    token: object,  #157 (line in Coconut source)
    body: Stream[T.Any],  #158 (line in Coconut source)
    names: T.Mapping[object, str]  #159 (line in Coconut source)
    ) -> _Reify[_C.Expr]:  #160 (line in Coconut source)
    number = await _new_id()  #161 (line in Coconut source)
    a = await _expr(bound, names)  #162 (line in Coconut source)
    b = await _expr(body, frozendict({**names, token: f"local_{number}"}))  #163 (line in Coconut source)
    return pure(_C.Local(bound.streamType, tp, f"local_{number}", a, b))  #164 (line in Coconut source)



if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _dropped(tp: T.Any, amount: int, stream: Stream[T.Any], node: _O.Node) -> _Reify[_C.Expr]:  #167 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, _O.Append, '_O.Append', 2)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if _coconut.isinstance(node, _O.Append):  #173 (line in Coconut source)
            buffer = _coconut.data_fields_tuple(_coconut.fields_of(_O.Append)(node))[0]  #173 (line in Coconut source)
            _coconut_case_node_1 = node  #174 (line in Coconut source)
            if amount >= len(buffer):  #177 (line in Coconut source)
                raise DropIndexOverflow()  #178 (line in Coconut source)
            if amount > 0xFFFFFFFF:  #179 (line in Coconut source)
                raise DropMaxViolation()  #180 (line in Coconut source)
            return _stream(stream, tp, _coconut_case_node_1).__fmap__(  #174 (line in Coconut source)
                lambda number: _C.Drop(tp, amount, number))  #175 (line in Coconut source)

        raise DropAppliedToNonAppend()  #182 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 tp, amount, stream, node', {"tp": 'T.Any', "amount": 'int', "stream": 'Stream[T.Any]', "node": '_O.Node', "return": '_Reify[_C.Expr]'})  #167 (line in Coconut source)
    def _dropped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("amount" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stream" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("node" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #169 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("amount")  #169 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stream")  #169 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("node")  #169 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_29,  #169 (line in Coconut source)
                    _O.Append):  #173 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26  #169 (line in Coconut source)
                    _coconut_match_set_name_amount = _coconut_match_temp_27  #169 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_28  #169 (line in Coconut source)
                    _coconut_match_set_name_node = _coconut_match_temp_29  #169 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, _O.Append, '_O.Append', 2)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_buffer = _coconut_match_temp_30[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #169 (line in Coconut source)
                        _coconut_match_check_1 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29,  #169 (line in Coconut source)
                            _O.Append, '_O.Append', 2, ())  #173 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #169 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #169 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #169 (line in Coconut source)
                node = _coconut_match_set_name_node  #169 (line in Coconut source)
                buffer = _coconut_match_set_name_buffer  #169 (line in Coconut source)

                if amount >= len(buffer):  #177 (line in Coconut source)
                    raise DropIndexOverflow()  #178 (line in Coconut source)
                if amount > 0xFFFFFFFF:  #179 (line in Coconut source)
                    raise DropMaxViolation()  #180 (line in Coconut source)
                return _coconut_tail_call_of(_stream(stream, tp, node).__fmap__)(  #174 (line in Coconut source)
                    lambda number: _C.Drop(tp, amount, number))  #175 (line in Coconut source)


        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 4:  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)

                raise DropAppliedToNonAppend()  #182 (line in Coconut source)



        if not _coconut_match_check_1:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dropped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #167 (line in Coconut source)




@do  #185 (line in Coconut source)
@_coconut_lazy_annotated  #186 (line in Coconut source)
async def _extern(tp: T.Any, name: str, samples: T.Any) -> _Reify[_C.Expr]:  #186 (line in Coconut source)
    found = await get  #187 (line in Coconut source)
    before = found.externs.get(name, tp)  #188 (line in Coconut source)
    if before != tp:  #189 (line in Coconut source)
        raise DifferentTypes(name, showPython(before), showPython(tp))  #190 (line in Coconut source)
    await put(found._replace(externs=frozendict({**found.externs, name: tp})))  #191 (line in Coconut source)
    return pure(_C.ExternVar(tp, name, samples))  #192 (line in Coconut source)



@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _stream(stream: Stream[T.Any], tp: T.Any, node: T.Any) -> _Reify[int]:  #196 (line in Coconut source)
    """mkStream: the number of a stream, which is found first if it isn't known yet."""  #197 (line in Coconut source)
    found = await get  #198 (line in Coconut source)
    known = lookup(id(stream), found.ids)  #199 (line in Coconut source)
    if known is not None:  #200 (line in Coconut source)
        return pure(known[0])  #201 (line in Coconut source)
    if found.nextId >= maxRecursion:  #202 (line in Coconut source)
        raise TooMuchRecursion(maxRecursion)  #203 (line in Coconut source)
    number = found.nextId  #204 (line in Coconut source)
    await put(found._replace(  #205 (line in Coconut source)
        nextId=number + 1,  #206 (line in Coconut source)
        ids=insert(id(stream), (number, stream), found.ids)))  #207 (line in Coconut source)
    expr = await _expr(node.rest(), _coconut_frozendict())  #209 (line in Coconut source)
    await modify(lambda now: now._replace(  #210 (line in Coconut source)
        streams=(_C.Stream(number, node.buffer, expr, tp), now.streams)))  #211 (line in Coconut source)
    return pure(number)  #213 (line in Coconut source)



@do  #216 (line in Coconut source)
@_coconut_lazy_annotated  #217 (line in Coconut source)
async def _trigger(trigger: Trigger) -> _Reify[_C.Trigger]:  #217 (line in Coconut source)
    guard = await _expr(trigger.triggerGuard, _coconut_frozendict())  #218 (line in Coconut source)
    args = await traverse(_arg, list(trigger.triggerArgs))  #219 (line in Coconut source)
    return pure(_C.Trigger(trigger.triggerName, guard, args))  #220 (line in Coconut source)



@_coconut_tco  #223 (line in Coconut source)
def _arg(stream: Stream[T.Any]) -> _Reify[_C.UExpr]:  #223 (line in Coconut source)
    return _coconut_tail_call_of(_expr(stream, _coconut_frozendict()).__fmap__)(lambda expr: _C.UExpr(stream.streamType, expr))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #223 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _observer(observer: Observer) -> _Reify[_C.Observer]:  #227 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_stream_0 = observer.observerName, observer.observerStream  #231 (line in Coconut source)


    return _coconut_tail_call_of(_expr(_coconut_where_stream_0, _coconut_frozendict()).__fmap__)(  #228 (line in Coconut source)
        lambda expr: _C.Observer(_coconut_where_name_0, expr, _coconut_where_stream_0.streamType))  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_observer)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _property(prop: Property) -> _Reify[_C.Property]:  #234 (line in Coconut source)
    return _coconut_tail_call_of(_prop(prop.propertyProp).__fmap__)(lambda found: _C.Property(prop.propertyName, found))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_property)  #234 (line in Coconut source)


if TYPE_CHECKING:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    def _prop(prop: Prop) -> _Reify[_C.Prop]:  #238 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #238 (line in Coconut source)
            if _coconut.isinstance(prop, _coconut.unhandled_data_type(Forall, 1)[0] or Forall) or _coconut.isinstance(prop, _coconut.unhandled_data_type(Exists, 1)[0] or Exists):  #238 (line in Coconut source)
                pass  #238 (line in Coconut source)
            else:  #238 (line in Coconut source)
                _coconut.match_must_be_total(prop)  #238 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Forall, 'Forall', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Exists, 'Exists', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(prop, Forall):  #240 (line in Coconut source)
            _coconut_case_stream_1 = _coconut.data_fields_tuple(_coconut.fields_of(Forall)(prop))[0]  #240 (line in Coconut source)
            return _expr(_coconut_case_stream_1, _coconut_frozendict()).__fmap__(_C.Forall)  #240 (line in Coconut source)
        if _coconut.isinstance(prop, Exists):  #241 (line in Coconut source)
            _coconut_case_stream_2 = _coconut.data_fields_tuple(_coconut.fields_of(Exists)(prop))[0]  #241 (line in Coconut source)
            return _expr(_coconut_case_stream_2, _coconut_frozendict()).__fmap__(_C.Exists)  #241 (line in Coconut source)


        raise _coconut.NotImplementedError  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    @_coconut_match_params('1 prop', {"prop": 'Prop', "return": '_Reify[_C.Prop]'})  #238 (line in Coconut source)
    def _prop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Forall if TYPE_CHECKING or _coconut_type(Forall) is _coconut_type else _coconut_checkable(Forall)):  #240 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Forall, 'Forall', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_32[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_2 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #240 (line in Coconut source)
                        _coconut_match_check_2 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_31, Forall, 'Forall', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #240 (line in Coconut source)

                return _coconut_tail_call_of(_expr(stream, _coconut_frozendict()).__fmap__)(_C.Forall)  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Exists if TYPE_CHECKING or _coconut_type(Exists) is _coconut_type else _coconut_checkable(Exists)):  #241 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Exists, 'Exists', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_34[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_2 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #241 (line in Coconut source)
                        _coconut_match_check_2 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, Exists, 'Exists', 1, ())  #241 (line in Coconut source)
            if _coconut_match_check_2:  #241 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #241 (line in Coconut source)

                return _coconut_tail_call_of(_expr(stream, _coconut_frozendict()).__fmap__)(_C.Exists)  #241 (line in Coconut source)



        if not _coconut_match_check_2:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prop', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #238 (line in Coconut source)




if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _in_order(pairs: T.Any, after: T.Any) -> T.Any:  #244 (line in Coconut source)
        """A list from pairs of the last one and those before."""  #244 (line in Coconut source)

        _coconut_case_item_0 = pairs  #247 (line in Coconut source)
        if _coconut.bool():  #247 (line in Coconut source)
            return list(after)  #247 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #248 (line in Coconut source)
        if _coconut.isinstance(pairs, _coconut.abc.Sequence) and not _coconut.isinstance(pairs, (_coconut.str, _coconut.bytes)) and _coconut.len(pairs) == 2:  #248 (line in Coconut source)
            x = pairs[0]  # pyright: ignore[reportGeneralTypeIssues]  #248 (line in Coconut source)
            before = pairs[1]  # pyright: ignore[reportGeneralTypeIssues]  #248 (line in Coconut source)
            return _in_order(before, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: after)))))  #248 (line in Coconut source)


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 pairs, after', {"pairs": 'T.Any', "after": 'T.Any', "return": 'T.Any'})  #244 (line in Coconut source)
    def _in_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """A list from pairs of the last one and those before."""  #244 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_3:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("after" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                if _coconut_match_args[0] == ():  #247 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("after")  #247 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_35  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_match_check_3:  #247 (line in Coconut source)
                after = _coconut_match_set_name_after  #247 (line in Coconut source)

                return list(after)  #247 (line in Coconut source)

        if not _coconut_match_check_3:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("after" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("after")  #248 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36[0]  #248 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_36[1]  #248 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_37  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)
                x = _coconut_match_set_name_x  #248 (line in Coconut source)
                before = _coconut_match_set_name_before  #248 (line in Coconut source)
                after = _coconut_match_set_name_after  #248 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #248 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, before), after)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)

                return _coconut_tail_call_of(_in_order)(before, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: after)))))  #248 (line in Coconut source)



        if _coconut_match_check_3 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_order', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




@do  #251 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
async def _spec(spec: Spec) -> _Reify[_C.Spec]:  #252 (line in Coconut source)
    items = runSpec(spec)  #253 (line in Coconut source)
    coreTriggers = await traverse(_trigger, triggers(items))  #254 (line in Coconut source)
    coreObservers = await traverse(_observer, observers(items))  #255 (line in Coconut source)
    coreProperties = await traverse(_property, properties(items))  #256 (line in Coconut source)
    found = await get  #257 (line in Coconut source)
    return pure(  #258 (line in Coconut source)
        _C.Spec(  #259 (line in Coconut source)
            _in_order(found.streams, ()), coreObservers, coreTriggers, coreProperties))  #260 (line in Coconut source)



def reified(spec: Spec) -> _C.Spec:  #265 (line in Coconut source)
    """What reify gives, if it isn't wanted in IO."""  #266 (line in Coconut source)
    return runState(_spec(spec), _Found())[0]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reified)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def reify(spec: Spec) -> IO[_C.Spec]:  #270 (line in Coconut source)
    """
    reify :: Spec' a -> IO Core.Spec
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: reified(spec))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #270 (line in Coconut source)


__all__ = [  #277 (line in Coconut source)
    "AnalyzeException",  #278 (line in Coconut source)
    "DifferentTypes",  #279 (line in Coconut source)
    "DropAppliedToNonAppend",  #280 (line in Coconut source)
    "DropIndexOverflow",  #281 (line in Coconut source)
    "DropMaxViolation",  #282 (line in Coconut source)
    "maxRecursion",  #283 (line in Coconut source)
    "reified",  #284 (line in Coconut source)
    "reify",  #285 (line in Coconut source)
    "TooMuchRecursion"]  #286 (line in Coconut source)
